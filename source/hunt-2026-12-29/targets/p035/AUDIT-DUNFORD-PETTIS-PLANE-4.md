*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is Sections 0 to 3 and 8 of the audited version of `NOTE-DUNFORD-PETTIS-PLANE.md`, and Section S as a second reader. The findings are carried out in the published version: for F1 the missing assertion was added to [R] as Lemma 1(iv); the additions F2 and F3 and the precisions in Section 3 below on the items Q-16 and Q-17 of the list of corrections are carried out in short form. Section 5 contains second derivations of Lemma 1.1 and of Proposition 1.2. [G] and the results quoted from [R] and [P] are taken as given; `AUDIT-DUNFORD-PETTIS-PLANE-1.md` and `AUDIT-DUNFORD-PETTIS-PLANE-2.md` are about [G], `AUDIT-PLANE-UNIFORM-MODULI-4.md` and `AUDIT-PLANE-UNIFORM-MODULI-5.md` about [R] and [P]. sha256 of the original report: 73e06c3bd0a0605ed415d2c75aec3ba392351ff001e812206c59b9a207c29d10.*

# Audit of `NOTE-DUNFORD-PETTIS-PLANE.md`, part 4: Sections 0, 1 (with 1.4), 2, 3 and 8; Section S as second reader

31 December 2026. Text: the audited version of [Q] = `NOTE-DUNFORD-PETTIS-PLANE.md` (sha256 `f7fb7551…`), with the audited versions of [G] = `NOTE-LAW-FOR-RARE-LABELS.md`, [R] = `NOTE-REDUCTION-TO-ARCS.md`, [P] = `NOTE-PLANE-UNIFORM-MODULI.md`, and a list of corrections that the authors had made before (items Q-1 to Q-18, G-1 to G-6, called "known corrections" below). The auditor is an AI agent; it had audited [R] and Sections 0 to 4 of [P] before (`AUDIT-PLANE-UNIFORM-MODULI-4.md`). I have not looked at the reports of the other auditors.

## 1. Outcome

**The part as a whole: VALID WITH MINOR FIXES.** Every lemma, proposition, theorem and corollary of my part is correct as stated, and with the known corrections the proofs are complete; I found no gap. The changes that are needed are small. Q-17 supplies a short proof that was missing. The other known corrections (Q-3 to Q-16, Q-18) make wording and references precise; I checked them one by one, and they are right (Section 3). One citation which is not in that list has to be changed (F1).

**Q-17: the proof given there is correct and complete.** [R], Section 3, states (3.1) and (3.2) without a proof, so the reference in 1.2 of [Q] pointed to nothing. I had derived (1.1) and (1.2) for myself while reading, but I had not noted that the proof is missing in [R].

I read Sections 0 to 3 and 8 four times line by line and the rest of the text three times, and I derived every estimate of my part and of Section S again, together with the use of Section S in Sections 4 to 7. [G] was taken as given.

| Statement | Verdict |
|---|---|
| Section 0: remark on real and complex spaces | VALID WITH MINOR FIXES (Q-6) |
| Lemma 0.1 | VALID |
| Lemma 0.2 (a), (b), (c) | VALID |
| Theorem Q, deduced from Theorem Q′ | VALID |
| Corollary Q (a), (b), (c), (d), deduced from Theorem Q′ | VALID WITH MINOR FIXES (wording and references: Q-7, Q-8) |
| 0.1 (what is settled and what is not) | VALID |
| 0.3 (idea of the proof, not used) | VALID WITH MINOR FIXES (Q-13) |
| (1.0), (1.3) | VALID |
| (1.1), (1.2) | VALID WITH MINOR FIXES (Q-17 supplies the missing proof) |
| Lemma 1.1 | VALID |
| Proposition 1.2 | VALID WITH MINOR FIXES (one citation: F1) |
| 1.4: order of the choices, table of the inequalities | VALID WITH MINOR FIXES (Q-10) |
| Section 2, definitions | VALID WITH MINOR FIXES (precisions: Q-3, Q-4, Q-11, Q-12) |
| Lemma 2.1 (quotation), (2.1), (2.2), (2.3), (2.4), (2.5) | VALID |
| Lemma 2.2, Lemma 2.3 | VALID |
| Lemma 3.1 for arbitrary $`B_j\subset F_j`$; $`D_j,\sigma_j,\delta_j`$ | VALID |
| Section 8 | VALID WITH MINOR FIXES (F1, Q-1, Q-14, Q-16, Q-17) |
| Theorem S, Lemmas S0 to S4 (second reader), and the way in which Sections 2 to 7 use them | VALID, given (W0)–(W3) and Lemma G1 of [G] |
| Theorem Q′ | VALID, as far as my part and the use of Section S are concerned |

## 2. Findings which are not in the list of known corrections

**F1. Proof of Proposition 1.2, citation "([R], Lemma 1)", and table 8.1.** *Minor.* The proof uses that the arcs of a chain have the same length $`\rho`$ and that two points of a chain have a distance at most $`4\rho`$. The *statement* of [R], Lemma 1, does not say this; it speaks of chains of one or four chord-arc arcs, of the covering and of the gaps. It follows from the *proof* there: a chain is one arc, or it consists of the four arcs of equal length into which the last remaining closed polygon is cut.

*Corrected text:* "The arcs of a chain have the same length $`\rho`$, and two points of the chain have a distance at most $`4\rho`$ (by the proof of [R], Lemma 1: a chain is one arc, or it consists of four arcs of equal length which form a closed polygon)." In table 8.1, row "[R], Lemma 1", last column: "1.2; Proposition 1.2 (equal length of the arcs of a chain, from the proof); Lemma 2.1". (The same citation is in [P], Proposition 1.1.)

**F2. Credits (0.1, 8.3).** *Optional additions.*

(i) Bourgain writes in Section 4 of the 1984 paper (p. 251): "Let $`U`$ be a $`d`$-dimensional compact manifold. Denote by $`C^{(k)}(U)`$ the space of complex-valued functions on $`U`$ which are continuous with all derivatives of order $`\le k`$. From a result of [10], the space $`C^{(k)}(U)`$ is linearly isomorphic to $`C^{(k)}(\Pi^d)`$." His [10] is B. S. Mitjagin, *The homotopy structure of the linear group of a Banach space*, Uspehi Mat. Nauk 25, 5 (1970), 63–106 (I have not seen that paper). So the statement of Corollary Q(b) on $`C^{(1)}(M)^{**}`$ also follows directly from Theorem Q; the proof in the text does not need this. The quotation also shows that Bourgain's spaces are complex, so the remark on complex scalars is needed for his question.

(ii) That $`\mathrm{Lip}_0(N)`$ is complemented in $`\mathrm{Lip}_0(ℝ^d)`$ is known: L. Candido, M. Cúth, M. Doucha, *Isomorphisms between spaces of Lipschitz functions*, arXiv:1809.09957v2, proposition on doubling subspaces in Section 1 (based on Lee and Naor); F. Mason quotes it as Proposition 10. One could say "this is known; we give the proof".

**F3. Small things.** *Optional.*

(i) 1.4, table: $`K_A\ge\frac{128}{\varepsilon'}`$ comes from [P], Lemma 2.3, which is not used here. It does no harm; what is needed is $`K_A\ge8`$ (Lemma 2.3) and $`K_A\ge\frac C\beta`$.

(ii) 1.4: some inequalities are used which are not in the table but follow from it (list in Section 6). One could add: "The other inequalities which are used follow from these."

(iii) 8.2 could name Lebesgue's density theorem (used in Proposition 1.2 and in Section 7).

(iv) Q-17: say "simple directed cycles", see Section 3.

I found nothing else. Four things which I had found before I saw the new state of the list are in it now: the entry Q-2 was wrong (now withdrawn), the sentence in 0.3 (Q-13), the reason in Lemma 4.2 (Q-15), the sources for $`W^{1,1}`$ (Q-16).

## 3. The corrections Q-1 to Q-18

**Q-17, the proof of (1.1) and (1.2).** I checked it by writing the proof out.

*Decomposition.* For fixed $`J`$ the weighted multigraph is finite and balanced at every vertex. As long as there is an edge of positive weight, there is a simple directed cycle; subtract from its edges the smallest of their weights. The balance is kept and one edge disappears. So the graph is a sum of simple directed cycles $`\Gamma`$ with weights $`w(\Gamma)>0`$, and the weight of an edge $`e`$ is $`\sum_{\Gamma\ni e}w(\Gamma)`$.

*(1.1).* Every chain gets the weight of its cycle. By [R], Lemma 1(ii), the pieces of the arcs cover $`\Gamma`$ exactly once, in its orientation and up to finitely many points; the additional segments have the label $`\mu`$. The labels $`i_k\ne0`$ of one $`J`$ are different, because the $`ℐ_k`$ are disjoint. So for $`i_k\ne0`$
```math
\sum_Aw_J(A)\int_{\lambda_A=i_k}\varphi(z_A)\,ds=\sum_{\sigma\in\Sigma_{i_k}}\Bigl(\sum_{\Gamma\ni\sigma}w(\Gamma)\Bigr)\int_{[p_\sigma,q_\sigma]}\varphi=\sum_{\sigma\in\Sigma_{i_k}}c_k\pi_{i_k}(\sigma)\int_{[p_\sigma,q_\sigma]}\varphi=c_k\int\varphi\,dv_{i_k}.
```

*(1.2).* Let $`L=\sum_\Gamma w(\Gamma)|\Gamma|`$. This is the sum of weight times length over the edges, so $`L\le\sum_kc_k+2\varepsilon_0\le\frac32`$, because $`\varepsilon_0\le\frac14`$. The label $`\mu`$ belongs to the edges $`\tau`$, of total length $`\le2\varepsilon_0`$, and to the additional segments, of total length $`\le2\varepsilon'L\le3\varepsilon'`$. The gaps are $`\le2\varepsilon'L\le3\varepsilon'`$ by [R], Lemma 1(iii). The total length is $`\le L+2\varepsilon'L\le\frac32+3\varepsilon'\le\frac{15}8<2`$, because $`\varepsilon'\le\frac18`$. $`\square`$

The text in Q-17 says the same, and its bracket has the right numbers. *One word could be added:* the cycles are *simple*; so each of them passes an edge at most once, and "the sum of the weights of the cycles through it" is exact. The new row of table 8.1 is right. The formulas were also tested for every $`J`$ in 240 random systems (Section 12).

**The other items.**

| Item | Result of the check |
|---|---|
| Q-1 | Editorial. I cannot check who read what; the new sentence is only more exact. |
| Q-2 (withdrawn) | The withdrawal is right. In the open scan of the paper the first page has no printed number, contains the quoted sentence word for word and ends with "$`E`$-valued func-"; the next page begins with "tions on $`G`$" and has the printed number 246; the last page is 253. So the sentence is on p. 245, and the paper has the pages 245–253. The two optional additions are right, too. |
| Q-3 | Right. With this definition the zero vector is allowed and a vertical vector $`\ne0`$ is not; (2.3) and Lemma 2.2 need exactly this. |
| Q-4 | Right. [P] has $`K_2=\frac{100}{\varepsilon'\beta_1}`$, for $`\mathrm{Tr}(p)`$ and for its Lemma 2.3. Here one only needs that $`2D(p)\le K_2\ell`$, $`2K_2c_\sigma=\epsilon`$, and that $`s`$ has a distance $`\ge2K_2\ell`$ from the ends of a piece. |
| Q-5 | Right; notation only. |
| Q-6 | Right, and needed: the old sentence covers spaces of functions, but not their biduals. Proof in Section 4. |
| Q-7 | Right. For continuous fields the essential supremum is the supremum, and they form a closed subspace; the proof covers both spaces without a change, and (d) still fits. |
| Q-8 | Right. Lemma 0.2(c) is used for $`\mathrm{Lip}_0(N)`$ and $`W^{1,\infty}(M)`$ with $`Y=\mathrm{Lip}_0(ℝ^2)`$, then for the space $`X^3`$ with $`X`$ in the place of $`Y`$ and with 3 operators, and for the complemented subspace of $`X^3`$ with $`X^3`$ in the place of $`Y`$ and with one operator. |
| Q-9 | Right. I went through all places where $`V(Q)`$ occurs: it cancels in Case I and in (5.4), it is $`v_1`$ in both cases of Lemma 6.1 and constant on $`𝖦'`$ in Section 7. At the two other places (preparation in 5.2, points of level $`j`$ in Case (β)) $`Q`$ is shown to be attached before $`o(Q)`$ is used. |
| Q-10 | Right. $`\frac R{2K_2\epsilon_2}\ge10K_6R`$ means $`\frac1{\epsilon_2}\ge2000K_6`$, and this follows from the row. In Lemma 5.1 only the statement of (S5) on the points of $`E`$ is used, so $`\theta_3=1`$ is possible. |
| Q-11 | Right. The intervals of a phase have a length $`\ge h_1=K_Ah_0>h_0`$; so the arc is chord-arc between their ends. |
| Q-12 | Right. Two segments which do not lie on one line have at most one common point, so $`X_\times`$ is finite. |
| Q-13 | Right as a heuristic sentence. (Exactly: $`\#K_p(J)\le1`$ for kept points; for a given point with high probability.) |
| Q-14 | Editorial. |
| Q-15 | Right. It uses $`\beta_1<\frac12`$, which follows from the table, and $`2D(p)\ge2h_*=h_1`$. |
| Q-16 | Right. I read p. 1 (title) and pp. 10–15 of the notes; the theorem on p. 12 is "If $`n>1`$, then $`\dot W^{1,1}(\Omega)`$ does not have DP." The joint authorship is stated in the announcement of the talk of 24 September 2026 on the [public page of the seminar](https://math.osu.edu/events/joint-sigma-and-analysis-and-operator-theory-seminar-fedor-nazarov-0). In Pham's Theorem 1.2(ii) the inclusion $`\ell_2\to\ell_q`$, $`q>2`$, factors through $`W^{k,2}(𝕋^n)\subset W^{k,1}(𝕋^n)`$, $`n\ge3`$. With the DPP of $`W^{k,1}(𝕋^n)`$ the second factor, which is weakly compact, would map the images of the unit vectors to a norm null sequence; but it maps them to unit vectors. So the conclusion is right. I did not check the proofs of these texts. *One precision:* in the public file of the notes the page with the number 11 is missing (the pages are numbered 0 to 10 and 12 to 48), and this must be the page on which the spaces and the sets $`\Omega`$ are introduced; the abstract of the talk has only "where $`\Omega\subsetℝ^n`$, and $`n\ge2`$". So it is safer to write "for the sets $`\Omega\subsetℝ^n`$, $`n\ge2`$, considered there". |
| Q-18 | Right. In the proofs (G6) and (N3) are applied only to points which are active in $`P`$: $`D(o)\le3\delta_j(x)\le\ell(P)`$, and $`D(o)\le5K_7\rho`$, $`D(p)\le\rho`$, both $`\le\ell(P_0)`$. Otherwise there is nothing to prove. |

G-1 to G-6 concern [G], which is not my part; G-6 is a trivial inequality and right.

## 4. Section 0

**Real and complex.** $`x^*\mapsto\mathrm{Re}\,x^*`$ is an isometry of $`(X^*)_{ℝ}`$ onto $`(X_{ℝ})^*`$; so weakly null sequences are the same, and realification commutes with all duals. $`\mathrm{Im}\,\langle x_n,x_n^*\rangle=-\mathrm{Re}\,\langle ix_n,x_n^*\rangle`$, and $`(ix_n)`$ is weakly null, too. $`(X\oplus X)^{(m)}=X^{(m)}\oplus X^{(m)}`$, and the DPP passes to finite sums. This is Q-6.

**Lemma 0.1.** *First step.* The functions $`|\langle f_i,\cdot\rangle|`$ on the weak* compact ball $`B_{X^*}`$ are continuous, bounded and tend to 0 pointwise, so weakly in $`C(B_{X^*})`$. Mazur's theorem, applied successively to the tails, gives $`ℐ_k,\pi_k`$ for *all* $`k\inℕ`$ for the given $`𝜼`$, before $`\varepsilon_0`$ is used. *Second step.* $`\Omega=\prod_{k\ge1}ℐ_k`$ is compact; $`|\langle v,y_{i_k}\rangle|`$ is continuous on $`\Omega\times B_{X^{**}}`$ and tends to 0 at every fixed $`((i_m),v)`$, because $`i_k\ge\minℐ_k\to\infty`$. Mazur gives $`q`$ and $`c_k`$ for the given $`\varepsilon_0`$. Since *absolute values* are summed, $`|\sum_{k\in K}c_k\langle v,y_{i_k}\rangle|\le\sum_{k\le q}c_k|\langle v,y_{i_k}\rangle|\le\varepsilon_0`$ for every $`K`$, all labels and all $`v`$; this is (0.3). The order is $`𝜼\to(ℐ_k,\pi_k)\to\varepsilon_0\to q,c_k`$, as claimed.

**Lemma 0.2.** (a) First $`X^{***}=(X^*)^{**}`$ with the span of the $`f_i`$ as space of functionals, then $`X^{**}`$ with the span of the $`y_i'`$. (0.3) is a condition on the norms of finitely many elements of the first span, (0.2) on the norms of signed sums in the second one, so both are kept; the pairing is multiplied by $`(1+\varepsilon)^{-2}\ge\frac12`$. (b) For $`u\in B_{X^*}`$ the restriction to $`Z`$ is in $`B_{Z^*}`$; this gives (0.2). $`\|\Gamma^{-1}\sum c_ky_{i_k}\circ\sigma_m\|\le\varepsilon_0`$, and the pairings tend to at least $`\delta/\Gamma`$. (c) From $`\sum_j\langle b_ja_jf_i,y_i\rangle\ge\delta`$ one index $`j`$ works for a set of $`\pi_k`$-measure $`\ge\frac1M`$. (0.2) holds with $`M\eta_k`$. For (0.3) one applies the hypothesis to the $`M`$ sets $`\{k\in K:j(k)=j\}`$; here (0.3) *for every* $`K`$ is needed, and it is available.

**Theorem Q.** "Free of systems" passes to $`X^{**}`$ with $`\frac\delta2`$, so to all even duals; these have the DPP by Lemma 0.1. The odd duals follow, because the DPP of $`X^*`$ implies that of $`X`$. $`C^{(1)}(𝕋^2)`$ is free of systems by Lemma 0.2(b), with $`W^{1,\infty}(𝕋^2)`$ as the larger space, and then its bidual is.

**Corollary Q.** (a) *Extension operator.* $`|𝖤f(x)-f(z)|\le4|x-z|`$ for $`z\in N`$. For $`|x-x'|\ge\frac14d(x)`$ the bound is $`4|x-z|+4|x'-z|\le36|x-x'|`$; for $`|x-x'|<\frac14d(x)`$ all $`z_a`$ which occur have a distance $`\le5d(x)`$ from $`z`$, and $`\sum_a|\varphi_a(x)-\varphi_a(x')|\le C|x-x'|/d(x)`$. $`𝖤f(0)=f(0)=0`$. The partition of unity of Lemma S2 works in $`ℝ^2`$ with the Euclidean norm. A change of the base point and bi-Lipschitz maps give isomorphisms.

(b) *Charts.* With $`𝖤_jg(x_1,-x_2)=4g(x_1,\frac{x_2}2)-3g(x_1,x_2)`$ the values and the tangential derivatives fit ($`4-3=1`$), and the normal derivatives, too ($`-(2-3)=1`$). $`a_jf`$ has its support in a fixed compact set and vanishes in a fixed neighbourhood of 0, which does not depend on $`f`$; so there is one $`m_0`$ for all $`f`$. $`b_j`$ is bounded on $`\mathrm{Lip}_0(ℝ^2)`$, because $`|g(x)|\le|x|\mathrm{Lip}(g)`$ on the compact support. $`\sum_jb_ja_jf=\sum_j\tilde\chi_j\chi_jf=f`$. The norms of $`\sigma_m:W^{1,\infty}(M)\to C^{(1)}(M)`$ are bounded, and $`\sigma_mf\to f`$ in $`C^{(1)}(M)`$ for $`f\in C^{(1)}(M)`$, since $`a_jf\in C^1_c(ℝ^2)`$.

(c) *Fields.* $`v=\bar v+(-\partial_2f,\partial_1f)`$, and $`v\mapsto(\bar v,f)`$ is an isomorphism onto $`ℝ^2\oplus\{f\in X:\int f=0\}`$, with $`X=W^{1,\infty}(𝕋^2)`$ for the bounded and $`X=C^{(1)}(𝕋^2)`$ for the continuous fields. This space is the range of the projection $`(g_1,g_2,g_3)\mapsto(\int g_1,\int g_2,g_3-\int g_3)`$ in $`X^3`$.

(d) follows from "free of systems" for each of these spaces.

## 5. Section 1

**1.1.** Local reflexivity for the Lipschitz-free space, whose dual is $`\mathrm{Lip}_0(ℝ^2)`$, then approximation by finitely supported elements of the unit ball. There are only finitely many conditions, so (1.0) follows; (0.2) is not touched. For a $`J`$ with labels which are switched off one uses (1.0) with $`K=\{k:i_k\ne0\}`$; so $`\|y^J\|\le2\varepsilon_0`$ for *every* $`J`$. This is the second place where "for every $`K`$" is needed; the first one is Lemma 0.2(c).

**1.2.** (1.1), (1.2): Section 3 above.

**1.3.** $`F_z`$ is a decreasing left-continuous step function with $`F_z(0)=1`$, so $`r^*(z)`$ exists; $`F_z(R)<\varkappa`$ for $`R>r^*`$, so the probability of $`|A|>r^*(z)`$ is $`\le\varkappa`$. $`𝒵,\lambda,x,z,l,\varpi_z`$ do not depend on the random $`J`$.

**Lemma 1.1, second derivation.** Fix $`(k,i)`$, $`i\ne0`$, and restrict $`\lambda`$ to $`\{l(\zeta)=(k,i)\}`$. Its image under $`z(\cdot)`$ is, by (1.1) for each $`J`$ with $`i_k=i`$, the measure $`\sum_{J:i_k=i}ℙ(J)c_k\,\omega_{J,z}\{|A|\ge r^*(z)\}\,v_i(dz)=c_kℙ(i_k=i)F_z(r^*(z))\,v_i(dz)`$, and its disintegration is $`\varpi_z`$, because on a fibre the weights are proportional to $`\Lambda(A)`$. So
```math
\int_{\{l=(k,i)\}}g\,d\lambda=c_k\,ℙ(i_k=i)\int F_z(r^*(z))\Bigl(\int g\,d\varpi_z\Bigr)dv_i(z)\ge\varkappa\,c_k\,ℙ(i_k=i)\int\Bigl(\int g\,d\varpi_z\Bigr)dv_i(z).
```
With $`g=𝔼^{k,i}g_J`$ and the sum over $`(k,i)`$ this is the Lemma: $`ℙ(i_k=i)\,𝔼^{k,i}`$ is the part of $`𝔼`$ on $`\{i_k=i\}`$, and $`\varpi_z,v_i`$ do not depend on $`J`$. The small factors $`c_k`$, $`ℙ(i_k=i)`$ are on both sides.

**Proposition 1.2, the numbers.** On $`G_{𝒞}`$: $`\frac{2\beta_0}\varkappa\le\frac\delta{128A_0}`$. Off $`G_{𝒞}`$: length $`\varkappa+\frac{2\beta_0}\varkappa\le\frac\delta{64A_0}`$, times $`2A_0`$. Sum: $`\frac\delta{64}+\frac{6\delta}{400}+\frac\delta{128}+\frac\delta{32}\approx0.070\,\delta`$, and the left side is $`\ge\frac12\cdot\frac\delta2=\frac\delta4`$. (P1) is used only for distances $`\le4\rho\le4\min(|\zeta|,|\zeta'|)`$, since $`|\zeta|\ge r^*(z)\ge\rho`$. The label $`\mu`$ enters only through its length.

**Proposition 1.2, second derivation (random strands).** It avoids the condition $`\varpi_z(𝖦_J)\ge\frac12`$, the points of density, and the comparison of different strands over one point.

1. There are finitely many arcs. So every $`𝒟_i`$ is, up to finitely many points, a finite disjoint union of open intervals $`\Delta`$ such that the points $`(A,s)`$ with $`z_A(s)\in\Delta`$ form finitely many *passages*: a passage $`e`$ is an interval of parameters of one arc $`A_e`$ which $`z_{A_e}`$ maps by a translation onto $`\Delta`$. $`r^*`$ is constant on $`\Delta`$. Let $`S_\Delta`$ be the sum of $`\Lambda(A_e)`$ over the passages over $`\Delta`$ with $`|A_e|\ge r^*_\Delta`$; as above $`S_\Delta\ge\varkappa\,ℙ(i_k=i)\,c_k\pi_i(\sigma)`$ for $`\Delta\subset[p_\sigma,q_\sigma]`$, $`i\inℐ_k`$.
2. For every $`\Delta`$ choose, once for all $`J`$, one of these passages at random: $`e_\Delta=e`$ with probability $`\Lambda(A_e)/S_\Delta`$. For $`z\in\Delta`$ let $`\zeta(z)\in𝒵`$ be the point of $`e_\Delta`$ over $`z`$; it has the distribution $`\varpi_z`$.
3. For a chain $`𝒞\in𝒞_J`$ let $`G_{𝒞}`$ be the set of its points with $`\lambda_A(s)\ne\mu`$, $`|A|\le r^*(z)`$, $`\zeta(z)\in𝖦_J`$, $`z=z_A(s)`$, and $`\Psi_{𝒞}(A,s)=𝖴_J(\zeta(z))`$. By (P1) $`\Psi_{𝒞}`$ is $`A_0`$-Lipschitz in the positions, as before. Over one $`\Delta`$ the map $`s\mapsto\zeta(z_A(s))`$ is a translation of the parameter along *one* arc; so the relative derivative of $`\Psi_{𝒞}`$ at $`(A,s)`$ *is* $`\partial𝖴_J(\zeta(z))`$.
4. Let $`b`$ be the mean over $`J`$ of the weighted integral of $`|\Psi_{𝒞}'-(f_{\lambda_A}\circ A)'|`$ over the $`G_{𝒞}`$, and $`c`$ the mean weighted length of the points with $`\lambda_A\ne\mu`$ off the $`G_{𝒞}`$. By (1.1), Lemma 1.1 and (P2), (P3) their means over the choice of the passages are at most $`\frac{\beta_0}\varkappa\le\frac\delta{256A_0}`$ and $`\varkappa+\frac{\beta_0}\varkappa\le\frac{3\delta}{256A_0}`$. So there is a choice with $`b+2A_0c\le\frac{7\delta}{256}`$.
5. As in the text $`\frac\delta4\le A_0(2\varepsilon_0+6\varepsilon')+b+2A_0c\le\frac\delta{64}+\frac{6\delta}{400}+\frac{7\delta}{256}<0.06\,\delta`$, a contradiction. $`\square`$

## 6. The parameters, 1.4

**Order.** Every number depends only on the preceding ones and on $`\delta`$. $`\bar A,\hat A,A_2,A_3,A_0`$ are absolute, because $`C_*`$ in Theorem S is absolute: the only place where $`\theta_0`$ could enter is the overlap bound 2500 in Lemma S2, and it does not depend on $`\theta_0`$, since the norm $`|y|+\theta_0|t|`$ is used; the factor $`1/\theta_0`$ in (S.10) is absorbed by $`\eta_S\le c\,\theta_0\eta`$. $`\theta_0=\min(\frac1{100},\frac{\beta_0}{100\hat A})`$ depends on $`\delta`$ only and comes before $`\beta_5,\beta,K_A,\tau,C_0,\dots`$, so before all grid constants; no number of labels occurs. $`C_0`$ (Lemma 2.1) depends on $`\theta_0,\varepsilon',\beta,\tau,K_A`$, not on $`\beta_1`$. $`\epsilon_2`$ comes before $`m_0`$, $`K_7,K_8`$ and $`\epsilon`$; $`m_0=m_0(C_0,K_0,\epsilon_2)`$. $`𝜼`$ is the last choice before the system; $`q,c_k,\pi_k`$ and $`V_0`$ belong to the system, and $`h_0`$ comes after it. There is no circle.

**Inequalities which are used and not in the table, with the row from which they follow.**

| Used | Where | Follows from |
|---|---|---|
| $`c_\sigma\le\frac1{100K_2}`$; $`\epsilon^2(\frac1\epsilon+2)<1`$ | Section 3; Lemma 4.1 | $`\epsilon\le\frac1{50}`$ |
| $`c_\sigma(K_3+1)\le1`$, $`c_\sigma(K_7+1)\le1`$ | preparation in 5.2; Case (β) of 6.1 | $`\epsilon\le\frac1{K_3}`$, $`\epsilon\le\frac1{100K_0K_7}`$ |
| $`\epsilon\le\frac1{80K_0}`$ | (6.4) | $`\epsilon\le\frac1{100K_0K_7}`$ |
| $`c_\sigma K_9>3K_4`$, $`\epsilon(K_9R-2R')\ge h`$ | Case I.2 | row $`K_9`$ (needed: 2400 in the place of 4000, plus a small term) |
| $`\frac1{\epsilon_2}\ge\frac{2400K_4}{c_D\theta_0\varepsilon'}`$, $`\frac1{\epsilon_2}\ge\frac{2400K_6}{c_D\theta_0\varepsilon'}+\frac{6\epsilon K_6}{c_D}`$, $`\frac1{\epsilon_2}\ge20K_2K_6`$ | Cases I.2, III, end of the preparation | row $`\epsilon_2`$ |
| $`\kappa K_9\le1`$, $`4\kappa K_3\le1`$, $`\frac{14400\,\kappa K_6}{c_D\theta_0\varepsilon'}\le1`$ | Cases I.2, II, III | row $`\kappa`$ (with $`c\le\frac1{14400}`$) |
| $`40\eta K_4,\ 10\eta(K_3+1),\ 40\eta K_6\le1`$; $`2K_8\eta,\ 10K_7\eta\le1`$ | "small" in Section 5; Lemma 6.1 | row $`\eta`$ |
| $`10K_7\rho\le\frac{K_8\rho}3`$ | (N3) in 6.1 | $`K_8\ge100K_7`$ |
| $`2(\eta_S+\hat A\theta_0+\sum\eta_k)\le\frac{\beta_0}4`$ | (P2) | $`\theta_0\le\frac{\beta_0}{100\hat A}`$, $`\eta_S\le c\theta_0`$, $`\bar\eta`$ small |
| $`C\beta+2C_0(32\theta+C\nu_4+\nu)+2m_0(\theta_1+\nu)+\nu\le\frac{\beta_0}4`$ | (P3) | $`\beta=c_0\beta_0`$, rows $`\theta`$, (6.2), $`\nu_4`$, $`\nu`$ |
| $`\eta_S\le\theta_0`$, $`\kappa\le\frac12`$, $`\nu_3\le\frac12\nu_2\le\frac14`$, $`\bar\eta\le1`$ | Section S | items 5 to 7 |

So everything that is used is in the table or follows from it, and the table can be satisfied in the given order (tested with exact arithmetic, Section 12).

**No constant depends on $`q,c_k,\pi_k,ℙ(i_k=i)`$.** Sums over the labels occur in (2.1), (2.5), Lemma S0, (n4), (G7) and (P2), where only $`\sum\eta_k`$ or $`\sum\eta_k^{1/2}`$ enters, and in Lemma S1, where Bessel's inequality is used. In (1.1)–(1.3) only $`\sum c_k=1`$ is used.

## 7. Section 2

**2.1.** The definitions agree with [P], 2.1. The proof of [P], Lemma 2.1, uses [R], Lemmas 1 and 2, (1.3), and the number $`V_0+\frac C{h_0}`$ of vertices; with the weights of 1.2 the cutting steps have the total weight $`\le\frac{2L}{h_0}\le\frac3{h_0}`$, and $`V_0`$ depends on the system, but $`h_0`$ is chosen after it. *Nothing in the parts of [P], Section 2, which are used here needs a bound for the number of labels or a uniform modulus.* In [P] such bounds enter only in the definition of $`𝒯_1`$ ("flat labels", [R], Lemma 5) and in the choice of $`\theta_0=c_0/n`$; both are replaced here.

**(2.1).** $`𝔼g_J(s)\le\sum\eta_k`$ at almost every $`s`$, because the derivatives are limits of values of functionals $`u_h`$ with $`\|u_h\|\le1`$ which do not depend on the labels. If $`\mathrm{Fl}_J`$ fails, then the inequality fails for $`k_0=k`$, and this event does not depend on $`i_k`$; so $`ℙ^{k,i}(\mathrm{Fl}_J^c)\leℙ(𝖬g_J>\kappa)\le\nu_3`$ for *every* $`(k,i)`$. Only the measure of the exceptional $`(A,s)`$ is estimated in the mean. There is no union over labels. (2.5) has the same structure, with Lemma G1 of [G].

**$`𝒯`$, $`X_\times`$.** $`\lambda(𝒯^c)\le3\lambda(𝒯_1^c)\le3\beta+\nu`$ by the dyadic maximal inequality. $`X_\times`$ is finite, and $`\{(A,s):A(s)\in X_\times\}`$ is finite, since an arc passes a point only finitely often.

**(2.2)** is [P], (2.3); its proof uses only $`12\tau K_A\le\frac{\theta_0\varepsilon'\beta_5}{800}`$, $`|m_{𝖨}|\ge\varepsilon'`$ (chord-arc) and the definition of a phase. **(2.3)** and the preceding inequality hold also if $`|s-s'|\le D_{𝖨}(s')`$, because then $`|A(s)-A(s')|\le D_{𝖨}(s')`$. **Lemma 2.2:** for $`|s''-s|\ge\beta_5D(p)`$ (2.2) with $`h=\max(D(p),|s''-s|)\le T(p)`$ gives an angle $`\le1.05\,\theta_0`$, and $`\tan(1.05\,\theta_0)\le2\theta_0`$.

**Lemma 2.3.** With $`L=\frac{\varepsilon'}2h=\frac{50R'}{\theta_0}`$ the points $`x(q')\pm Le(q')`$ are on different sides of the line of $`q`$ at a distance $`\ge L\sin\frac{\theta_0}2-R'\ge\theta_0L(\frac1\pi-\frac1{50})>\frac{\theta_0L}{10}`$, and the arcs stay in strips of half width $`\frac{\theta_0L}{20}`$; so they cross. $`p`$ and $`p'`$ are joined by at most three steps (through $`p_1`$ or $`p_2`$ or both), and each of them costs $`2\kappa h`$ for the labels outside of $`M`$. $`M`$ contains one label for each of the four points, so $`\#M\le4`$ for every $`q`$, and these labels contribute $`\le4|x(p)-x(p')|`$.

**(2.4).** One label is 1-Lipschitz, the others have the total oscillation $`\le\kappa\rho`$.

## 8. Section 3

I proved Lemma 3.1 again for arbitrary $`B_j\subset F_j`$. (a) If $`p\in\mathrm{Rem}_{j+1}`$, then $`T(p)<\epsilon s_j(x(p))\le\epsilon s_j(x)+|x-x(p)|`$; so $`T^*_{j+1}\le\epsilon s_j`$. (b) $`F_j\ne\emptyset`$ if $`\mathrm{Rem}_j\ne\emptyset`$; $`\sup_{\mathrm{Rem}_{j+1}}T\le\epsilon^j\max|A|`$ and $`T\ge\ell_b>0`$; so there are at most $`1+\log(\max|A|/\ell_b)/\log(1/\epsilon)`$ levels. (c) is the definition. (d) If $`i\le j-2`$, then $`d_{i+1}(x(p))\le T(p)/\epsilon`$, against (c) for the level $`i+1<j`$. (e) $`T_j^*(x(p))\ge T(p)>0`$. If $`d_j(x(p))=0`$, then there are $`o_n\in B_i`$ with one $`i<j`$, $`x(o_n)\to x(p)`$, $`D(o_n)\to0`$; as $`D=0`$ or $`D\ge h_*`$, they belong to last phases, so $`\ell_b=T(o_n)\ge\epsilon s_i(x(o_n))\to\epsilon s_i(x(p))>T(p)\ge\ell_b`$, a contradiction.

$`D_j`$ is an infimum of 1-Lipschitz functions. If $`D_j(x)=0`$, then $`x`$ is a common point of two closed pieces with an angle $`\ge\theta_0`$ (there are finitely many pieces), so $`x\in X_\times`$; points of $`𝒫`$ do not lie there. $`\mathrm{Lip}(\sigma_j)\le\max(\frac\epsilon{2K_2},\frac1{100K_2})=\frac1{100K_2}`$. $`\sigma_j`$ is bounded, because $`s_1=T_1^*\le\max|A|`$ and $`s_{j+1}\le\epsilon s_j`$. For $`p\in F_j`$ all of $`\sigma_j,\sigma_{j-1},\delta_j,\delta_{j-1}`$ are positive at $`x(p)`$. None of these objects depends on $`J`$ or on the grids: $`B_j`$ uses $`ℙ_\omega`$ and the admissibility, which is defined by probabilities.

## 9. Section S and its use in Sections 2 to 7

I derived (S.1)–(S.10), Lemmas S0 to S4 and (S1)–(S5) again, with all cases, and found no error. The decisive points are these. *Lemma S1:* $`𝔼\varphi\varphi_{k'}=𝔼\varphi_{k'}^2`$, so $`\sum_{k'}ℙ(k'\in K_p(J))\le\frac{4\nu_3}{\nu_2^2}`$ for every $`q`$, and for $`k'\ne k`$ the event does not depend on $`i_k`$. *(S2):* if $`p`$ is exceptional for $`k`$ and no point of $`ℋ_{k,i_k}`$ is near, then $`p'\in𝒩_{k,i_k}`$, so $`K_{p'}(J)=\{k\}`$, and both numbers $`c_J`$ come from the same interpolation (Lemma S3(b)). *(S5), Case A3:* a point which is exceptional for another label $`k'`$ has a point of the net $`E'`$ near it which is not exceptional for $`k'`$; so the reference points are near, and the bound is $`\hat A\max(D(p),\theta_3\rho)`$.

The hypotheses are satisfied at all places where Sections 2 to 7 use Section S:

* *4.2.* The angles between active points of $`P`$ are $`<\theta_0`$, since $`D_j\ge\frac\ell{c_D}`$ on $`P`$; $`𝖨(p)`$ is an interval of the phase ($`2D(p)\le K_2\ell`$, $`2K_2\ell\le\epsilon s_j\le T(p)`$); by Lemma 2.2 the $`Y_w`$ are $`2\theta_0`$-Lipschitz graphs with $`|Y_w-y_P|\le5\ell`$, and those of the last phases are affine on $`I_P`$, because $`s`$ has a distance $`\ge200\,\ell`$ from the ends of the piece. $`𝒜_*`$ lies over $`X_\times`$, so $`p^\sharp\notin𝒜_*`$.
* *Order.* The laws in $`𝒫_j`$ depend on $`F_j`$, and $`B_j`$ on these laws; $`F_{j+1}`$ on $`B_1,\dots,B_j`$. There is no circle, and no dependence on $`J`$.
* *Lemma 4.2* uses only Lemma S0 (an unconditional estimate of a measure), Lemma 4.1 and Chebyshev's inequality for $`\omega`$. *Lemma 5.1* uses (S1), (S4), (S5) under $`ℙ^{k,i}`$ for fixed $`\omega`$, at $`\le C`$ points of $`𝒪(p)`$, which depend on $`𝒟_j'`$ only, while the admissibility depends on $`𝒟_{j-1}`$.
* *Proposition 5.2* uses (S2) for every $`J`$: Case I.1 with $`2R`$, Case II(a) with $`12R`$; there I get $`29.4R+24\kappa R+2\eta R\le30R`$ for the remaining terms.
* *Lemma 6.1* uses (S2) with $`3\rho`$ and (S5) with $`\rho_1=10K_7\rho\le\ell(P_0)`$, $`\theta_3\rho_1=\rho`$, for a set $`E`$ which does not depend on $`J`$ for fixed $`\omega`$; the constant $`90\hat A`$ comes from $`D(o)\le\frac32\cdot60\rho`$.
* *(P2)* uses (S3); a countable decomposition is sufficient, so the number $`q+1`$ of the sets $`𝖳_r`$ does not matter.

## 10. 0.1 and Section 8; literature

**No sentence of 0.1 is stronger than what is proved.** Theorem Q settles exactly the case $`k=1`$, $`d=2`$. The quoted sentence of Bourgain is verbatim (p. 245), and his result is described correctly: "We will prove that the dual of each of these spaces (and hence the space itself) has DPP". The remark on $`d=1`$ is right: $`C^{(k)}(𝕋)\cong C(𝕋)`$, whose bidual is an $`L^\infty`$-space. What is said about F. Mason's paper (Theorem 1, Corollary 2, Proposition 6; the duals $`\mathrm{Lip}_0`$ are not discussed) is right; I read the whole paper. The explanation in 8.3 why the failure of the DPP for $`W^{1,1}`$ does not contradict Theorem Q is right. I compared table 8.1 with all citations in the text; it is complete with Q-17 and F1. What 8.3 and 8.4 say about the work before the audits (who found or read what) I cannot check.

**Literature.** On 31 December 2026 I searched the arXiv (all 97 entries which mention "Dunford–Pettis", and further queries on spaces of Lipschitz functions, Lipschitz-free spaces of the plane, Sobolev spaces and biduals) and the web. I looked through the following texts for statements on $`\mathrm{Lip}_0(ℝ^d)`$ or on biduals of $`C^{(k)}(𝕋^d)`$: F. Mason, arXiv:2609.28842v1; T. Kania and J. Kąkol, *Kwapień's property (K) in Lipschitz-free spaces*, arXiv:2610.36194v1; J. Pham, arXiv:2611.29017v1 (Sobolev martingales) and arXiv:2612.15855v1; K. Kazaniecki, A. Tselishchev and M. Wojciechowski, arXiv:2307.08396v2; R. J. Aliaga and others, arXiv:2606.02918v2; M. González and T. Kania, arXiv:2102.03838; S. Hamad, hexagon:2612.05193 (21 December 2026; it treats $`ℱ(X)`$ for Banach spaces $`X`$, not the duals). **I found no other source for Theorem Q,** and nothing that contradicts it. A search of this kind proves nothing.

## 11. The common points

1. *Order of the choices:* Section 6.
2. *Under $`ℙ^{k,i}`$ for every $`(k,i)`$:* $`\mathrm{Fl}_J`$ at the points of $`𝒯_1`$, (2.5), (S1), (S4), (S5), Lemmas 5.1 and 6.1. *Only in the mean:* (W1), Lemma S0, the measure of $`𝒯_0\setminus𝒯_1`$, Lemma 4.2. This is sufficient for (P2), (P3), which need $`ℙ^{l(\zeta)}`$ at one strand point at a time. Unions occur only over bounded numbers of points ($`C`$ reference points, $`𝒪(p)`$, the net, $`C_0`$ phases, $`m_0`$ scales), never over labels.
3. *Independent of $`J`$:* $`𝒜,\Lambda,𝒵,r^*,\varpi_z`$, $`𝒯_0,𝒯_1,𝒯,X_\times,𝒫`$, $`F_j,B_j,d_j,s_j,D_j`$, the squares, $`o(Q)`$, the witnesses, $`𝒩_{k,i}`$, $`\mathrm{Ref}(p)`$ (for given $`(k,i)`$), $`E,E',𝒜_*`$. Independent of the grids as well: everything up to $`D_j`$, and the witnesses.
4. *For every $`J`$:* (1.0)–(1.2), (W0), (S2), (S3), Proposition 5.2, Lemma 6.2, (P1). They have no exceptional events.
5. *Measurability:* nothing that matters is missing in my part. In 1.3 and in Proposition 1.2 all sets are finite unions of intervals or measurable subsets of finitely many arcs.
6. *Dangerous examples.* (i) One label: (0.3) with $`K=\{k\}`$ gives $`c_k\le\varepsilon_0/\delta`$, so $`q\ge\delta/\varepsilon_0`$ in every system; $`\mathrm{Fl}_J`$ and $`\mathrm{PF}`$ are trivial for $`q=1`$. (ii) Strands of the label $`i`$ which are bad exactly if $`i_k=i`$: allowed by (S.4), and treated by $`K_p(J)`$; see the test in Section 12. (iii) $`f_i`$ which oscillate at many scales: only $`𝔼|(f_{i_k}\circ A)'|\le\eta_k`$ enters, no scale. (iv) Strands of all lengths through one point: Lemma 3.1 does not count strands. (v) Very small $`ℙ(i_k=i)`$ or $`c_k`$: they cancel in Lemma 1.1. (vi) Huge $`q`$: Section 6. (vii) Blocks of unit vectors in $`\ell_2^n`$ are systems with $`\delta=1`$ for every $`𝜼,\varepsilon_0`$, if $`n`$ is large; so by Lemma 0.2(c) Theorem Q′ implies that $`\mathrm{Lip}_0(ℝ^2)`$ contains no uniformly complemented copies of $`\ell_2^n`$. I know no result that contradicts this.

## 12. Tests (scripts and logs in `checks/dunford-pettis-plane-4`; they prove nothing)

* `t_red_q.py`: 240 random systems with 2 or 3 groups of 1 to 3 labels, all $`J`$, $`c_k`$ down to $`2.2\cdot10^{-4}`$, $`ℙ(i_k=i)`$ down to $`9.5\cdot10^{-5}`$, 147984 arcs. The optimal transport, the cycles and the cutting of [R], Lemma 1, were computed. (1.1) and (1.2) for every $`J`$, Lemma 1.1, and the inequalities in both derivations of Proposition 1.2 held. The quotient $`S_\Delta/(\varkappa\,ℙ(i_k=i)c_k\pi_i(\sigma))`$ was $`\ge1`$, with equality in some cases.
* `t_levels_q.py`: Lemma 3.1, (4.1), the angles in one square, (4.3), and the count in Lemma 4.1 for 160 random configurations (70517 strand points, 3 to 7 levels, $`K_2=100`$, $`\theta_0\in\{0.01,0.05,0.3\}`$, several rules for $`B_j`$, among them $`B_j=\emptyset`$, $`B_j=F_j`$ and $`B_j=`$ one point; integer coordinates of 110 bits). No violation.
* `t_params_q.py`: the parameters chosen in the order of 1.4 with exact rational arithmetic, for 96 choices of $`\delta`$, of the absolute constants and of the growth of $`C_0,K_0,m_0`$; 53 inequalities (the table, the list in Section 6, and the arithmetic of the cases). No violation.
* `t_theoremS.py`: the definitions of Section S carried out literally, for every $`J`$, in a model with discrete times, in which the strands of the label $`(k,i)`$ are bad exactly if $`i_k=i`$, and as wild there as (W0) allows. With $`q=3`$ (50 models) the quotient in (S2), that is $`|f_J(\hat x(p))+\widehat W(p)-f_J(\hat x(p'))-\widehat W(p')|`$ divided by the largest of the distance and of $`D(p),D(p')`$, was at most $`10.6\,(\bar A+1)`$ and the slope in (S3) at most $`\eta_S+11.5\,(\bar A+1)\theta_0`$; with $`q=4`$ (25 models, 625 choices of $`J`$ each) the numbers were $`3.3`$ and $`15.7`$. There were $`2.7\cdot10^7`$ kept pairs $`(J,p)`$, $`2.8\cdot10^6`$ of them with an exceptional label, and $`1.2\cdot10^8`$ pairs of points with two different exceptional labels. Without the correction $`c_J`$ the quotient in (S2) was between $`5\cdot10^2`$ and $`1.2\cdot10^5`$. So the correction does what the proof says; the quotients have the same order for both values of $`q`$. The set $`𝒜_*`$ was empty in all models, so its role was not tested.

## 13. Limits

I took [G] (so also [V] and [BOX]) and the results which are quoted from [R] and [P] as given; I had checked the latter in an earlier audit, and I compared every quotation with the statement and its hypotheses. I read Sections 4 to 7 completely, but my part there was only the use of Section S. I did not check the corrections G-1 to G-5. This is the audit of an AI agent, not a refereeing by a human.
