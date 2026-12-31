*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 6 of the note (now `NOTE-PART-6.md` and `NOTE-PART-6-2.md`), Sections 33, 37 and 38, the sources, the literature, and the logic of the whole. The corrected texts in Section 3 of this report are in the published version of the note, with a few additions which are due to the other reports and to the author. Finding 16 is not used, because the sentence was changed for another reason. The advice at the end of finding 9 was not carried out: of the paper of Bourgain and Kaloshin only the abstract was read, as the note says. sha256 of the original report: f651e3498760aab2471cdbe31a8d21b9d4d8a98008ffdc85a98c8648c7f2ee7d.*

# Audit C of Part 6: Sections 33, 37, 38, sources, literature, logic of the whole

31 December 2026. Object: the audited version of Part 6 of the note, 65365 bytes, sha256 dcf564f2...20de00 (checked). I read the whole text. I looked at no report of another reader.

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap and no error in a proof. I re-derived Section 37 line by line and, as a second reader, Sections 34 to 36. The fixes concern what the theorems decide, the literature, and one short argument in Section 37. Three of them must be made before publication:

1. Kuksin's Problem 7.5 is about *local* perturbations. Theorem 12 does not decide it. The text reads as if it did.
2. Problem 4.18 of Huang and Kuksin is answered only if stability means closeness $`\varepsilon^a`$, uniformly for all smooth data in a ball. The sentences just before the problem use a weaker meaning, a change $`o(1)`$, and this is not refuted.
3. Recent positive results on the same equation are missing, above all G. Huang, arXiv:2610.34601v3.

| Item | Verdict |
|---|---|
| Theorem 12: statement, quantifiers, logic | VALID |
| Corollary 12.1 | VALID |
| Introduction ("What is shown") | VALID WITH MINOR FIXES |
| 33.3, comment 2; 33.5 | VALID |
| 33.3, comments 1, 3, 4, 5 | VALID WITH MINOR FIXES |
| (37.1) and its proof | VALID |
| Theorem 13 and Section 37 | VALID WITH MINOR FIXES |
| Section 38 | VALID WITH MINOR FIXES |
| Second reader: Proposition 34.1, in particular 34.6 | VALID |
| Second reader: (36.1), (36.2), (A4), 36.7, 36.8 | VALID |

*Corollary 12.1.* The quantifiers are right: for all $`a,b,R>0`$ and $`p\ge2`$ the threshold for $`\varepsilon`$ depends on $`(a,b,R,p)`$, and $`F`$ does not. By 36.8 "the solution" has a meaning.

*Comments 1 and 2 in 33.3.* The facts are right. By (35.1) and Lemma 35.1 $`|\dot I_n|\le C\varepsilon(1+\|u(0)\|_0)^{80}`$. $`𝒥_0`$ is constant by (F2). $`𝒥_1+\varepsilon F`$ is the Hamiltonian of (33.2) and $`F`$ is bounded on balls of $`H^0`$, so $`𝒥_1`$ changes by at most $`C\varepsilon`$ for all times. Only the word "optimal" in comment 1 needs an explanation (finding 4).

## 2. Findings

Section 3 contains the corrected texts; "→ 3.4" points to the one that belongs to a finding.

### 2.1 Must be changed (the proofs are not affected, but the reader is told too much)

**1. Kuksin's Problem 7.5 is not decided** (introduction; 33.3, comment 3).
The problem is about his equation (4.8), $`\dot u=\frac14\partial_x(u''+3u^2+\varepsilon f(x,u))`$. The functional $`F`$ of Theorem 12 is not local. The sentences "S. Kuksin asked for such a result for all smooth data" and "For the functional $`F`$ of Theorem 12 this fails" read as a disproof.
What is true: the analogous statement for all analytic functionals is false. For this one $`F`$ it fails for every $`K>0`$ and all $`a,b`$, as soon as $`𝒥_2`$ is among the first $`\tilde m`$ integrals. It does no harm here that solutions and changes tend to $`0`$: $`K`$ is only an upper bound, and the problem demands closeness $`\varepsilon^a`$.
The original is openly available (ETH preprint of 2002, doi:10.3929/ethz-a-004447062; Problem 7.5 on p. 22, equation (4.8) on p. 17). So "We could not open the original text" must go. → 3.2, 3.4, 3.12

**2. The meaning of "stability" in Problem 4.18** (33.3, comment 3; 38.1).
The quotation is correct word for word, and $`F`$ is in the class of equation (4.1) of [HK]: there $`F`$ only has to be "an analytic functional on $`H^1`$". But the text does not mention what [HK] write directly before it: they expect "long-time stability (at least in time interval of order $`\epsilon^{-p}`$, $`p\ge1`$,) for some solutions", and "Theorem 4.7 and Corollary 4.16 imply such a stability for $`p=1`$ and for typical initial data, if the perturbation $`f`$ is smoothing". Theorem 4.7 there says for typical data: the actions stay within $`\rho`$ of the averaged ones if $`\varepsilon\le\varepsilon_\rho`$, for every $`\rho>0`$; for Hamiltonian perturbations the averaged actions are constant.
So two weaker readings of the problem are not refuted: (i) the change is $`o(1)`$, also for the times $`T_0/\varepsilon`$; (ii) the threshold for $`\varepsilon`$ may depend on the datum $`u_0`$. The sentence in comment 3 is correct as a conditional statement. Without this remark a reader will think that the problem is closed. → 3.4, 3.9, 3.10

**3. Missing literature** (38.3, "Stability"). I searched arXiv, zbMATH Open, Crossref and OpenAlex on 31 December 2026.

* G. Huang, arXiv:2610.34601v3 (17 December 2026), Theorem 2.2: *the same equation* with analytic $`F`$, near finite-gap tori with a fixed set of open gaps, no condition on the frequencies. The actions change by $`O_\delta(r_0^2+\varepsilon^{2\delta})`$, $`\delta<\frac14`$, on $`[0,T_0/\varepsilon]`$. Theorems 6.2, 6.4 and Corollary 6.5 give longer times.
* D. Bambusi, P. Gérard, Math. Z. 307 (2024), article 54 (arXiv:2312.02833v1), Theorem 2.2: Benjamin–Ono equation, bounded analytic perturbation, exponentially long times near $`N`$-gap states, exponent $`1/(2(N+1))`$.
* T. Kappeler, R. Montalto, Comm. Math. Phys. 385 (2021), 1871–1956 (arXiv:2009.02721v2), Theorem 1.1: local perturbations of KdV, times of order $`\varepsilon^{-2}`$ near most finite-gap tori.
* S. Kuksin, *Three theorems on perturbed KdV* (2008), 85–92: closed; described in Huang's Section 1.3, together with an unpublished draft of T. Kappeler and S. Kuksin (2009).

None of them contradicts Theorem 12. There the solutions tend to $`0`$ and have about $`11.5\log\frac1\varepsilon`$ open gaps. In Huang's theorem only the empty set of fixed gaps is then possible, and $`r_0^2`$ is at least of the size of the changes.
**I found no earlier result like Theorems 12 and 13 for KdV, NLS or Benjamin–Ono.** The sentence "We do not know of a published result of this kind for KdV or NLS" can stay. → 3.11

### 2.2 Should be changed

**4. "The trivial time is optimal up to powers of $`\log\frac1\varepsilon`$"** (33.3, comment 1; 38.1, item 2). Imprecise. Let $`𝒯(\varepsilon,\delta)`$ be the time up to which $`I_{13}`$ moves by at most $`\delta`$ for all smooth data in a ball. Trivially $`𝒯\ge c\delta/\varepsilon`$. Theorem 12 gives directly only $`𝒯\le\varepsilon^{-1}\ell^{1196p+2820}`$ for $`\delta<\frac12\ell^{-4p-11}`$. For $`\delta=\varepsilon^a`$ a factor $`\varepsilon^{-a}`$ is lost. If one divides $`[0,T]`$ into equal parts, one gets $`𝒯\le4\delta\varepsilon^{-1}\ell^{1200p+2831}`$ for all these $`\delta`$, and then the sentence is true. For fixed $`\delta`$ nothing is proved. → 3.3, 3.9

**5. Smallness of the solutions** (title, introduction, 38.1). It is stated in (33.4), in comment 4(b) and in 38.2, but not in the title, in "What is shown" and in 38.1. Also, (33.5) could be taken for growth of norms. In the limit the eight actions change by 12.3 percent (from $`6\kappa`$ to about $`(6\pm0.74)\kappa`$), but $`\|u\|_2^2`$ changes only by the relative amount $`9\cdot10^{-8}`$. → 3.1, 3.2, 3.9

**6. Ambiguous quantifier in 38.1, item 1.** "For the perturbed KdV equation (33.2) with an analytic functional $`F`$ ... no estimate ... holds" can be read as "for every $`F`$", which is false ($`F=0`$). The heading "Settled" is also too strong for a question whose terms are not fixed; "Proved" is better. → 3.9

**7. Section 37: analyticity near $`0`$.** (B3) of [KM] says that $`𝖭`$ is real analytic on the set of nonnegative sequences. It does not say what this means at the boundary point $`0`$. The analogue of (36.5) needs Cauchy's estimates in a full complex neighbourhood of $`0`$. (For KdV, [HK] state analyticity in a neighbourhood.) The repair in 3.8 is complete.

**8. 33.3, comment 4, is incomplete.** Two more things are not refuted.
(d) Stability for data bounded in a fixed complex strip, which Kuksin mentions directly after Problem 7.5. The data of Theorem 12 are not of this kind: for $`n=24K\ge17\ell`$ one has $`|\hat u_n|+|\hat u_{-n}|\ge(\kappa\rho)^{1/2}`$, while a bound in the strip $`|\mathrm{Im}\,x|<s`$ gives $`C\varepsilon^{106s}`$.
(e) Stability for a bounded number of open gaps.
Also Kuksin's Problem 7.6 (a change $`\ge\delta>0`$ independent of $`\varepsilon`$) is not solved, not even for analytic functionals. → 3.4, 3.5, 3.10

**9. Finite dimension** (33.3, comment 5; 38.3). "A finite-dimensional example can be written in the Birkhoff coordinates" is a heuristic; say "one expects". In the examples of Bourgain and Kaloshin the drift is of *order one* and the system depends on $`\varepsilon`$; in Theorem 12 the change tends to $`0`$ but $`F`$ is fixed. Bounemoura (Section 1) already writes that their result "indicates that for infinite dimensional Hamiltonian systems, Nekhoroshev's mechanism does not survive and that 'fast diffusion' should prevail". This expectation must be credited. For given $`\varepsilon`$ the orbit of Theorem 12 lives in a system with $`2m+3\approx1.44\log\frac1\varepsilon`$ degrees of freedom, so it is the same regime. The author should read Part I of Bourgain–Kaloshin (free to read at the publisher) before publication. → 3.6, 3.11

**10. Bourgain's question is not mentioned**, although the text is meant as a partial answer to it. → 3.7

### 2.3 Editorial

11. Introduction: the Hamiltonian is *concave* in the actions, see (36.4). → 3.2
12. References which a reader of a separate file cannot resolve: "Parts 1 to 5", "Section 15 of Part 3" and "simpler than there" (header); "Section 17 of Part 3" and "the one of Part 3" (38.3); "problem sheet P136" (comment 3, References); `check6.py` (38.4; attach it or delete the sentence). → 3.11, 3.12
13. 36.6, last sentence: property 4 of 35.1 speaks of solutions, but the vector field is needed. Add: "Differentiating the KdV solution with initial value $`u`$ at $`t=0`$ one gets $`d\Psi(u)[\partial_x\nabla H(u)]=𝖷_{H_K}(\Psi(u))`$ for smooth $`u`$."
14. 35.1, property 3: this is not literally the statement of [HK]. Their basis vector with the index $`-n`$ is $`\sqrt2\sin(2\pi(-n)x)=-\sqrt2\sin2\pi nx`$ (equation (1.2) there), while 33.1 uses $`+\sqrt2\sin2\pi nx`$. So the map $`\Psi`$ of the text is the map of [HK] followed by $`v_{-n}\mapsto-v_{-n}`$, $`n\ge1`$. This is why (35.1) has the opposite sign of (3.7) in [HK]. Both signs are right (I checked them with $`u_t=-u_{xxx}`$), and nothing else changes, but one sentence should say it.
15. 38.3: "$`F`$ satisfies the hypothesis ..." holds after multiplication by a constant, because Theorem 4.1 of [HK] demands $`|F|+\|\nabla F\|_M\le1`$ near the tori. The KAM theorem then applies to this very $`F`$, for a fixed number of gaps and small $`\varepsilon`$. This is consistent with Theorem 12.
16. 38.2, item 2, is correct as an explanation. For a small one-gap wave I found $`\omega_n-(2\pi n)^3\approx4\langle u^3\rangle(2\pi n)^{-3}=O(I^2)`$ for $`n\ne1`$, by an expansion and numerically. So "do not decrease fast in $`n`$" can be replaced by "decrease only like $`n^{-3}`$".
17. Section 37, "This is well known": give a reference. A passage which is commented out in the TeX source of [KM] states $`\omega_n=4\pi^2n^2+4\sum_j𝖨_j-2𝖨_n+O(𝖨^2)`$, the derivative of (37.1), and names B. Grébert, T. Kappeler, Milan J. Math. 71 (2003), 141–174, and S. Kuksin, J. Pöschel, Ann. of Math. 143 (1996), 149–179. I did not read these two papers.

## 3. Corrected texts

**3.1 Title.** "... on the circle with an analytic Hamiltonian perturbation of size $`\varepsilon`$: small smooth solutions whose actions change within the time $`\varepsilon^{-1}(\log\frac1\varepsilon)^C`$"

**3.2 What is shown.** "The KdV equation on the circle is integrable, and its Hamiltonian is a strictly concave function of the actions near the origin (T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, Comm. Math. Phys. 346 (2016), 191–236). In finite dimension this would give stability of the actions over exponentially long times under every analytic Hamiltonian perturbation of size $`\varepsilon`$ (Nekhoroshev). S. Kuksin asked to prove or disprove such a statement for KdV with the local perturbations $`\varepsilon\partial_xf(x,u)`$ and all smooth data (Problem 7.5 in *Fifteen years of KAM for PDE*). G. Huang and S. Kuksin asked whether a long-time stability result under Hamiltonian perturbations holds for all smooth data (Problem 4.18 in [HK]). We construct one analytic, translation invariant functional $`F`$ such that for the equation $`u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_x\nabla F(u)`$ the third integral $`𝒥_2`$ of the KdV hierarchy and eight fixed actions of certain small smooth solutions change by a power of $`1/\log\frac1\varepsilon`$ within the time $`\varepsilon^{-1}(\log\frac1\varepsilon)^C`$. The norms of these solutions also tend to $`0`$ like a power of $`1/\log\frac1\varepsilon`$, and along the solution they keep their order of magnitude. So for the class of all analytic functionals $`F`$ no estimate $`|𝒥_2(u(t))-𝒥_2(u(0))|\le\varepsilon^a`$, $`a>0`$, can hold for all smooth data in a ball and all $`t\le\varepsilon^{-1-b}`$, $`b>0`$. A weaker stability, for which the change only has to tend to $`0`$ as $`\varepsilon\to0`$, is not refuted. $`F`$ is explicit in the Birkhoff coordinates, but it is not local. For the perturbations $`\varepsilon\partial_xf(x,u)`$ nothing is proved, and Problem 7.5 itself is not decided."

**3.3 Section 33.3, comment 1, from "So a change ..." on.** "So a change of an action by $`\delta`$ needs at least the time $`c\,\delta\varepsilon^{-1}`$. For $`p\ge2`$ and $`R>0`$ let $`𝒯(\varepsilon,\delta)`$ be the supremum of the times up to which $`|I_{13}(u(t))-I_{13}(u(0))|\le\delta`$ for all solutions with smooth data in the ball $`\|u(0)\|_p\le R`$. Then, with $`c=c(R)>0`$,
```math
c\,\delta\,\varepsilon^{-1}\le𝒯(\varepsilon,\delta)\le4\,\delta\,\varepsilon^{-1}\ell^{1200p+2831}\qquad\text{for }0<\delta<\tfrac12\ell^{-4p-11}\text{ and small }\varepsilon.
```
For the second inequality let $`A\ge\frac12\ell^{-4p-11}`$ be the change of $`I_{13}`$ in Theorem 12. If $`\delta\le\frac A2`$, divide $`[0,T]`$ into $`N=\lceil A/\delta\rceil-1\ge\frac A{2\delta}`$ equal parts. As $`N\delta<A`$, the change is larger than $`\delta`$ on one of them, and the value of $`u`$ at its left end is a smooth datum in the ball. If $`\delta>\frac A2`$, take $`[0,T]`$ itself. In this sense the trivial time is optimal up to powers of $`\log\frac1\varepsilon`$. For fixed $`\delta`$ Theorem 12 gives no upper bound."

**3.4 Section 33.3, comment 3.** "*The questions.* (i) [HK], Section 4.6, says that a Nekhoroshev type stability may hold for (33.2) at least for data near the origin, but that no exact statement is available. It expects 'long-time stability (at least in time interval of order $`\varepsilon^{-p}`$, $`p\ge1`$,) for some solutions' and asks: 'Problem 4.18 Is it possible to prove a long-time stability result for perturbed KdV under hamiltonian perturbations, e.g. for equation (4.1), that holds for all "smooth" initial data?' By Corollary 12.1 the answer is negative for the class of all analytic functionals $`F`$, if long time means $`\varepsilon^{-1-b}`$, $`b>0`$, or longer and stability means that $`𝒥_2`$ (or each action) stays within $`\varepsilon^a`$, $`a>0`$, of its initial value, uniformly for smooth data in a ball. Theorem 12 does not answer the question if stability only means that the change tends to $`0`$ as $`\varepsilon\to0`$. This weaker meaning occurs in [HK]: the averaging theorem (Theorem 4.7), which is cited there as a stability result for $`p=1`$ and typical data, gives closeness $`\rho`$ for $`\varepsilon\le\varepsilon_\rho`$, for every $`\rho>0`$. For all smooth data this remains open, also for the times $`T_0/\varepsilon`$ with fixed $`T_0`$. The question also remains open if the threshold for $`\varepsilon`$ may depend on the datum.

(ii) Kuksin's Problem 7.5 (ETH preprint, p. 22) asks to prove or disprove: for any $`m\ge1`$ and $`K>0`$ there are $`a,b\in(0,1)`$ such that every solution of the perturbed KdV equation with $`H_1(u_0),\dots,H_m(u_0)\le K`$ satisfies $`|H_j(u(t))-H_j(u_0)|\le\varepsilon^a`$ for $`0\le t\le\exp(\varepsilon^{-b})`$ and $`j=1,\dots,\tilde m`$. Here $`H_j`$ are the Hamiltonians of the KdV hierarchy, $`\tilde m\le m`$, and $`\tilde m\to\infty`$ as $`m\to\infty`$. The equation there, (4.8), has the local perturbation $`\varepsilon\partial_xf(x,u)`$ (up to normalization). The functional $`F`$ of Theorem 12 is not of this form, so Problem 7.5 is not decided here. Theorem 12 shows that the analogous statement for the equations (33.2) with analytic functionals $`F`$ is false: for this one $`F`$ it fails for all $`K`$, $`a`$ and $`b`$ as soon as $`𝒥_2`$ is among the first $`\tilde m`$ integrals, and already for $`0\le t\le\varepsilon^{-1-b}`$. (Take $`p\ge\max(2,m)`$ in Theorem 12. The data tend to $`0`$ in $`H^p`$, so for small $`\varepsilon`$ they satisfy the condition with every $`K`$.) Kuksin adds that the statement might be easier for analytic data with $`|u_0|\le K`$ in a fixed complex strip; for such data nothing is shown here. Problem 7.6 there asks for solutions for which some $`H_j`$ changes by at least $`\delta>0`$, independent of $`\varepsilon`$. This is not solved here, not even for analytic functionals."

**3.5 Section 33.3, comment 4, add.** "(d) Data which are bounded in a fixed complex strip. The data of Theorem 12 are finite-gap potentials, hence analytic in $`x`$, but they are not bounded in any fixed strip uniformly in $`\varepsilon`$. (e) Data with a bounded number of open gaps. The solutions of Theorem 12 have about $`11.5\log\frac1\varepsilon`$ open gaps; for a fixed set of open gaps see 38.3."

**3.6 Section 33.3, comment 5, first sentence.** "For times $`\exp(\varepsilon^{-b})`$ with fixed $`b`$ the failure in this class of functionals was to be expected: in finite dimension the exponent $`b`$ of the Nekhoroshev theorem has to tend to $`0`$ as the dimension grows (see Section 1 of Bounemoura's paper cited in 38.3), and one expects that finite-dimensional examples can be transferred to any finite number of Birkhoff coordinates."

**3.7 Section 33.3, new comment 6.** "*Bourgain's question.* J. Bourgain wrote: 'Presently, there do not seem to be satisfactory PDE counterparts of the Nekhoroshev theorem under convexity assumption of the Hamiltonian, even endowing the phase space with the weak topology' (Lect. Notes Pure Appl. Math. 186 (1997), 17–38, final section). For KdV and the defocusing cubic NLS the literal counterpart (uniformly for all smooth data in a ball and for each analytic perturbation of size $`\varepsilon`$, a change of at most $`\varepsilon^a`$ for times $`\varepsilon^{-1-b}`$ or longer) is false by Theorems 12 and 13, also in the weak topology, because single actions with fixed numbers change. A counterpart has to restrict the data or the perturbation, or to admit a larger change, or to be content with times close to $`\varepsilon^{-1}`$." (I know the quotation only from the problem sheet P136.)

**3.8 Section 37, after "Birkhoff coordinates".** "*Analyticity near $`0`$.* The function $`𝒩=ℋ^{nls}\circ\Phi^{-1}`$ is real analytic near $`0`$ on the space of the sequences $`v=(x_n,y_n)`$ with the norm $`|v|_1^2=\sum\max(1,|n|)^2(x_n^2+y_n^2)`$. Let $`𝒩=\sum_kq_k`$ be its expansion in homogeneous polynomials; so $`|q_k(v)|\le Cr^{-k}|v|_1^k`$ for complex $`v`$. As $`𝒩`$ depends only on the actions, each $`q_k`$ is invariant under the rotations of every pair $`(x_n,y_n)`$. So on sequences with finite support $`q_k=0`$ for odd $`k`$, and $`q_{2k}(v)=g_k(𝖨)`$ with a homogeneous polynomial $`g_k`$ of degree $`k`$. For complex $`𝖨`$ with finite support take $`x_n=\sqrt{2𝖨_n}`$, $`y_n=0`$. This gives $`|g_k(𝖨)|\le C\big(2r^{-2}\sum\max(1,|n|)^2|𝖨_n|\big)^k`$. So $`\sum_kg_k`$ is analytic near $`0`$ in the space with the norm $`\sum\max(1,|n|)^2|𝖨_n|`$, and it equals $`𝖭`$ on the nonnegative sequences. Cauchy's estimates give (36.5) for $`V_3=\sum_{k\ge3}g_k`$ in this norm."

**3.9 Section 38.1.** "**Proved.** 1. There is one analytic functional $`F`$, that of Theorem 12, with the following property. Let $`p\ge0`$ and $`R,a,b>0`$. For every sufficiently small $`\varepsilon`$ the estimate $`|𝒥_2(u(t))-𝒥_2(u_0)|\le\varepsilon^a`$, $`0\le t\le\varepsilon^{-1-b}`$, fails for (33.2) with this $`F`$ and some smooth $`u_0`$ with $`\|u_0\|_p\le R`$. So no such estimate can be proved for the class of all equations (4.1) in [HK]. The data which violate it depend on $`\varepsilon`$ and tend to $`0`$, and the change is a power of $`1/\log\frac1\varepsilon`$. 2. In the sense of comment 1 in 33.3 the trivial time is optimal up to powers of $`\log\frac1\varepsilon`$ in this class. This is not proved for changes $`\delta`$ which do not tend to $`0`$. 3. The same holds for the actions of the defocusing cubic NLS on the circle, with another $`F`$."

**3.10 Section 38.2, add.** "5. *Stability with a change* $`o(1)`$, uniformly for smooth data in a ball, for the times $`T_0/\varepsilon`$ or longer (one reading of Problem 4.18 in [HK]); and the opposite, a change of at least $`\delta>0`$ independent of $`\varepsilon`$ (Kuksin's Problem 7.6)."

**3.11 Section 38.3.**

*The method.* Replace "Section 17 of Part 3 names the sources" by the sources: V. Kaloshin, M. Levi, Bull. Amer. Math. Soc. 45 (2008), 409–427, and V. Kaloshin, M. Levi, M. Saprykina, Comm. Pure Appl. Math. 67 (2014), 748–775 (arXiv:1104.0580v1, Section 2.2); both name U. Bessi, Nonlinear Anal. 26 (1996), 1115–1135, and J. Mather as the origin of the variational approach; G. A. Hedlund, Ann. of Math. 33 (1932), 719–739 (not read); V. Bangert, Ergodic Theory Dynam. Systems 10 (1990), 263–286, Section 5; M. Levi, ibid. 17 (1997), 187–203 (abstract). (I take these entries from Section 17 of Part 3.) For the tent map cite the published form of Part 3 (according to its header this is the paper `p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.pdf`, Theorem 2).

*Finite dimension.* "... constructed perturbations of size $`\varepsilon`$ of quasi-convex integrable systems with about $`\log\frac1\varepsilon`$ degrees of freedom for which the actions drift by an amount of order one in a time which is linear in $`\frac1\varepsilon`$, or $`\varepsilon^{-1-c}`$ in one of the analytic examples. There the system depends on $`\varepsilon`$. Bounemoura (Section 1) concludes that for infinite dimensional systems 'Nekhoroshev's mechanism does not survive and that "fast diffusion" should prevail', and remarks that one cannot simply let the dimension be infinite in these examples. So the phenomenon of Theorem 12 was expected. For given $`\varepsilon`$ our orbit, too, lives in a system with about $`1.44\log\frac1\varepsilon`$ degrees of freedom. New is, as far as we know, that one fixed analytic $`F`$ serves all $`\varepsilon`$, and that the integrable part is that of KdV or NLS. The changes here tend to $`0`$; those in finite dimension do not. See also J. Bourgain, J. Anal. Math. 80 (2000), 1–35, and Ergodic Theory Dynam. Systems 24 (2004), 1331–1357 (both not openly accessible, not read). B. Yu and Y. Li (arXiv:2610.29307v1) construct two fixed analytic non-local Hamiltonian equations on the circle with small solutions of finite support whose norm is amplified after a time with the optimal order of the logarithm; there the linear frequencies are constructed as well." After the quotation from [HK] on instability add: "(In [HK] instability means changes of order one; the changes in Theorem 12 tend to $`0`$.)"

*Stability.* "The KAM theorem for perturbed KdV and the averaging theorems for typical data on the time interval $`\varepsilon^{-1}`$ are described in [HK], Section 4. Near finite-gap solutions with a *fixed* set of open gaps more is known. G. Huang (arXiv:2610.34601v3, Theorem 2.2) considers (33.2) with analytic $`F`$ and solutions which stay bounded in a stronger norm. Without any condition on the frequencies the actions change by at most $`C_\delta(r_0^2+\varepsilon^{2\delta})`$, $`0<\delta<\frac14`$, on $`[0,T_0/\varepsilon]`$, where $`r_0`$ is the initial size of the other modes. For $`r_0\le C\varepsilon^{1/4}`$ and under similar hypotheses he reaches the time $`\varepsilon^{-1-\alpha}`$ with some $`\alpha>0`$ (Corollary 6.5). For local perturbations S. Kuksin (*Three theorems on perturbed KdV*, 2008, 85–92; not openly accessible, quoted from Huang's Section 1.3) states that the change is $`o(1)`$ up to the time $`\varepsilon^{-1}`$ for data with $`I_j=0`$ for $`j>n`$, $`n`$ fixed, and small $`L^2`$ norm, and T. Kappeler and R. Montalto (Comm. Math. Phys. 385 (2021), 1871–1956) prove orbital stability of most finite-gap solutions for times of order $`\varepsilon^{-2}`$. For the Benjamin–Ono equation D. Bambusi and P. Gérard (Math. Z. 307 (2024), article 54, Theorem 2.2) prove stability of all actions near $`N`$-gap solutions, for bounded analytic perturbations and times exponentially long in $`\varepsilon^{-1/(2(N+1))}`$. These results do not contradict Theorem 12, where the number of open gaps grows like $`\log\frac1\varepsilon`$ and the solutions tend to $`0`$. The functional $`F`$ satisfies, after multiplication by a constant, the hypothesis on $`F`$ and $`\nabla F`$ in the KAM theorem of [HK] (Theorem 4.1)."

*Optional, other instability results near integrable equations (I read the abstracts):* M. Guardia, Z. Hani, E. Haus, A. Maspero, M. Procesi, J. Eur. Math. Soc. 25 (2023), 1497–1551 (finite-gap tori in the cubic NLS on $`𝕋^2`$); H. Xu, arXiv:1508.01500v1 (cubic Szegő equation with a linear perturbation); Y. C. Li, arXiv:math/0607443v1 (discrete NLS, dimension 5); F. Giuliani, M. Guardia, arXiv:2204.10602v1 (lattices of pendula).

**3.12 References.** [KM]: add "Int. Math. Res. Not. IMRN 2018, no. 5, 1473–1531". Kuksin: "... 237–258. Read in the preprint of 2002, ETH Zürich, doi:10.3929/ethz-a-004447062: equation (4.8), Section 7." Add the works from 3.2, 3.7 and 3.11, each with a note on what was read, and as primary sources for the Birkhoff coordinates T. Kappeler, J. Pöschel, *KdV & KAM*, Springer 2003, and B. Grébert, T. Kappeler, *The defocusing NLS equation and its normal form*, EMS 2014 (both quoted through [HK] and [KM]). An open source for the NLS coordinates is B. Grébert, T. Kappeler, J. Pöschel, *Normal form theory for the NLS equation*, arXiv:0907.3938v1 (22 July 2009).

## 4. Independent verification of (37.1) and of the numbers

**(37.1), the proof of the text.** Re-derived, correct. $`\Phi^{-1}\circ d\Phi(0)`$ is canonical. $`ℋ^{nls}`$ and $`𝖭`$ have no cubic terms, so $`\{ℋ_2,\chi_3\}=0`$, and $`\chi_3`$ does not contribute at order four. The average of $`ℋ_4`$ over the periodic flow of $`ℋ_2`$ is $`\sum_{k,l}(2-\delta_{kl})|u_k|^2|u_l|^2=2M^2-\sum|u_k|^4`$.

**(37.1), a second derivation.** Take the plane wave $`\sqrt r\,e^{i(2\pi mx-\omega t)}`$ with $`\omega=4\pi^2m^2+2r`$. All its gaps but one are closed, so up to the numbering $`n\mapsto-n`$ it is the torus $`𝖨=r𝟏_m`$, and $`\partial𝖭/\partial𝖨_m=4\pi^2m^2+2r`$ there. The linearization at this wave has for $`n\ne m`$, with $`q=2\pi(n-m)`$, the frequency
```math
4\pi^2m^2+2r+4\pi mq+|q|\sqrt{q^2+4r}=4\pi^2n^2+4r+O(r^2)=\frac{\partial𝖭}{\partial𝖨_n}(r𝟏_m).
```
So the second derivatives of $`𝖭`$ at $`0`$ are $`4`$ for $`n\ne m`$ and $`2`$ for $`n=m`$. This is $`𝖭_2=2M^2-\sum𝖨_n^2`$.

**Numerical check** (an illustration, not a proof). I computed the actions from the Zakharov–Shabat discriminant. $`\sum𝖨_n=\|u\|^2`$ holds up to $`10^{-15}`$. For four families $`u=sv`$ the two sides of (37.1) without $`V_3`$ differ by a constant times $`s^6`$ to leading order. In the same way for (36.4), with the Hill discriminant: $`H-\sum(2\pi n)^3I_n+3\sum I_n^2=O(s^6)`$.

**Signs and constants in Section 37.** $`\dot\varphi_n=\partialℋ/\partial𝖨_n`$ and $`\dot{𝖨}_n=-\partialℋ/\partial\varphi_n`$ follow from $`\{x_n,y_n\}=-1`$ and agree with $`iu_t=-u_{xx}`$. $`M`$ is constant because $`\sum k_n=0`$. With $`\sigma=-64\kappa t`$ and $`\vartheta_n=\varphi_n-(4\pi^2n^2+4M)t`$ one gets $`\frac{d\vartheta_n}{d\sigma}=\frac{J_n}{32}-\dots`$, which is (36.6) with $`64=2\cdot32`$ (for KdV $`192=6\cdot32`$). $`𝖧`$ is even in $`X`$, so $`(P(-\sigma),-X(-\sigma))`$ is a solution. Only modes $`n\ge1`$ are used, with $`𝖨_n(u)=|u_{-n}|^2+\dots`$; this is harmless, because $`n^4=(-n)^4`$. All properties used are in [KM], Theorem 1.1, (B1) to (B4), up to finding 7.

**Numbers** (own program, exact arithmetic). The moments of $`𝐪(t)`$ of order $`0,\dots,5`$ are $`0,0,0,0,720,3600t+19800`$. $`\sum n^4D_j=\sum n^4Y_j=1440`$. $`\sum n^5D_j=172800j+46800`$ and $`\sum n^5Y_j=172800j+133200`$. $`|D_j|^2=|Y_j|^2=32`$. $`1440\big(3/\sqrt{11/6}-2/\sqrt{4/3}\big)=696.378\ldots`$ and $`658800/\sqrt{11/6}-439200/\sqrt{4/3}=106197.688\ldots`$ The exponent of the time is $`30+199(4p+11)+200(2p+3)=1196p+2819`$. In Section 37 $`T=\sigma_1/(64\kappa)`$ is larger by a factor $`3`$, which one factor $`\ell`$ absorbs.

## 5. Second reader: 34.6 and the parameters

**Step 1.** Correct. The arcs at the two ends of each $`\gamma_i`$ are disjoint, since $`|\gamma_i|\ge2L_1`$; so a bad $`\xi_i`$ gives a barrier on $`\gamma_{i-1}`$ and one on $`\gamma_i`$. The new points cost at most $`\frac{c_2}{50}K^{-4}\sqrt{𝗐}`$, half of the gain from the one index $`i_0`$ with $`\xi_{i_0}\in\partial𝒢`$. The linear terms are $`\sum(P_{i-1}-P_i)\cdot\xi_i\ge-0.21\,n_bK2^{-m}`$. Let $`Q=c_1c_2^2K^{-14}\Lambda^{-2}\sqrt{𝗐}`$. After this cost the gain per bad index is at least $`1.6\cdot10^{-9}Q`$, and by (A4) the loss is at most $`2.1\cdot10^{-10}Q`$.

**Step 2 and Conclusion.** Correct. $`X^*`$ exists because $`z`$ is strictly monotone on both arcs. $`N+1\le2^m`$. I also re-derived Lemmas 34.3 to 34.6, (34.6), (34.12), Section 35 and 36.2 to 36.8 and found no error.

**Parameters.** There is no circularity: $`c_*`$ is absolute, $`\rho,\kappa,𝗎,𝗐,\Lambda`$ depend on $`\ell`$ and $`p`$ (and on $`\varepsilon`$), and $`m`$ is chosen last. $`K\le\ell`$ holds because $`m\le\frac12\log_2\frac1\varepsilon+C\log\ell`$ and $`\frac1{2\log2}=0.7213`$. All five relations (36.2) hold. In (A4) $`r_e=(𝗐/𝗎)^{1/4}=(\kappa\rho)^4`$, and the last condition is the choice of $`m`$ together with $`K\le\ell`$.

**Numerical test of the mechanism** (outside the range of (A4), an illustration only). I minimized the Jacobi length for $`\frac12|P|^2-V`$ with constant $`U_j,W_j`$, starting from the broken line through the $`g_i`$. For $`m=6`$, $`𝗎=0.02`$, $`𝗐=0.01`$ the minimizer stays near all $`32`$ corners ($`|e|_\infty\le0.0074`$, $`|y|_\infty\le0.67`$), $`|P-P_i|\le0.022`$ on the $`i`$-th piece, and $`P_{y_0}`$ goes from $`0.0000`$ to $`0.3692`$. The theory gives $`\frac12/\sqrt{11/6}=0.3693`$.

**Attempts to break the theorem.** It is consistent with the conservation of $`\sum2\pi nI_n`$ (first moment $`0`$) and of $`𝒥_1+\varepsilon F`$ (third moment $`0`$, and $`|P|\to1`$ at both ends), with the KAM theorem, the averaging theorem and the results in finding 3.

## 6. Logic of the whole

* Proposition 34.1 uses Lemmas 34.2 to 34.6 and nothing from outside.
* Theorem 12 uses [HK], Theorem 3.2 (i) to (iv), and [HK], Section 3.6, whose quadratic term is proved again in 36.3. Then it uses (36.5), Lemma 35.1, (35.2), (35.5), 36.1 to 36.7 and Proposition 34.1.
* Corollary 12.1 uses Theorem 12 and 36.8.
* Theorem 13 uses [KM], Theorem 1.1, (37.1), the addition 3.8 above, Lemma 35.1 with other weights, 36.4 to 36.7 with $`64`$ in place of $`192`$, and Proposition 34.1.
* Parts 1 to 5 are not used. The claim of independence in the header is right. The unresolvable references are listed in finding 12.

## 7. What Theorems 12 and 13 mean

For KdV and for the defocusing cubic NLS there is one analytic, non-local Hamiltonian perturbation such that for every
small $`\varepsilon`$ some small smooth data with about $`12\log\frac1\varepsilon`$ active modes move fixed actions by a power of $`1/\log\frac1\varepsilon`$ in the time $`\varepsilon^{-1}(\log\frac1\varepsilon)^C`$.
*Bourgain:* the literal counterpart of Nekhoroshev's theorem (all smooth data in a ball, change $`\le\varepsilon^a`$, times $`\ge\varepsilon^{-1-b}`$)
is false for these two equations, even in the weak topology. A positive theorem must restrict the data or the
perturbation, or allow larger changes; near finite-gap tori such theorems exist.
*Huang–Kuksin, Problem 4.18:* negative for closeness $`\varepsilon^a`$, uniformly in a ball, for general analytic $`F`$.
Open for changes $`o(1)`$, for thresholds which depend on the datum, and for local $`F`$.
*Kuksin, Problem 7.5:* not decided, because it concerns local perturbations; its analogue for analytic functionals is false.
*Kuksin, Problem 7.6* (a change $`\ge\delta`$ independent of $`\varepsilon`$): not solved, because here the changes tend to $`0`$.

## 8. Sources

**Read** (at the places which I cite):

* [HK] G. Huang, S. Kuksin, arXiv:1309.1597v2 (23 October 2013): Sections 1, 3, 4.1, 4.4 to 4.6.
* [KM] T. Kappeler, R. Montalto, arXiv:1607.04454v1 (15 July 2016): Section 1.
* S. Kuksin, *Fifteen years of KAM for PDE*, ETH preprint of 2002: Sections 4, 6, 7.
* A. Bounemoura, arXiv:1006.2296v2 (8 November 2010): Section 1.
* G. Huang, arXiv:2610.34601v3 (17 December 2026): Section 1 and the statements in Sections 2 and 6.
* D. Bambusi, P. Gérard, arXiv:2312.02833v1 (5 December 2023): Theorem 2.2.
* T. Kappeler, R. Montalto, arXiv:2009.02721v2 (29 March 2021): Theorem 1.1 and the comments on it.
* T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, arXiv:1502.05857v1 (20 February 2015), and B. Yu, Y. Li, arXiv:2610.29307v1 (21 October 2026): the abstracts.

**Not accessible or not checked:**

* J. Bourgain, V. Kaloshin: I read only the abstract and Section 1 of Bounemoura. The article is free to read at the publisher, but I could not download it from here.
* J. Bourgain 2000 and 2004, S. Kuksin 2008: not openly accessible. I know them through a zbMATH review, an abstract, and Huang's Section 1.3.
* X. Yuan, J. Zhang, Nonlinearity 29 (2016), 603–656 (averaging for KdV with a special Hamiltonian perturbation and small data): not openly accessible, and the public abstract lacks its formulas. I could not compare it in detail.
* J. Bourgain 1997: I did not see the paper or the IHES preprint. I quote from the problem sheet P136.
* I did not check the proofs of the quoted theorems ([HK], [KM], Huang 2026).
* That there is no precedent rests on searches in titles, abstracts and reference lists.

The programs are in the folder `checks/part-6-audit-c`: `check_numbers.py`, `check_nls_actions2.py`, `check_kdv_actions.py`, `check_kdv_freq.py`, `check_J2.py`, `check_relative.py`, `chain_test.py`.
