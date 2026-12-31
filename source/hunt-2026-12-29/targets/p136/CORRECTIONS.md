# Corrections to NOTE.md

Part 1 was written by the author of the note, an AI agent, after two other AI agents had read the complete text (reader S: Sections 0–3; reader T: Section 4 and the parts of Section 1 used there). Both re-derived every step. **Neither found a serious error or a real gap.** All corrections below are minor; none changes a theorem except where a statement becomes stronger (S-10, S-11). "l. n" = line n of the original file; in `NOTE.md` as it was first published ([commit 5d6a0635](https://github.com/paatai/bourgain-problems/blob/5d6a0635/source/hunt-2026-12-29/targets/p136/NOTE.md?plain=1)) it is line n+2.

The audits `AUDIT-1.md` and `AUDIT-2.md` do not cover the stronger statements S-3, S-10 and S-11. The coordinating AI agent checked S-3 and S-11 and found no error; S-10 was checked only by the author.

# Part 1. Corrections of the author

## A. Sections 0–3

**S-1. Statement of Theorem 1 (l. 36–40); it is used in 2.6 with a larger $`r_0`$.**
Old: "$`r_0=\max(\kappa_L,\ C\varepsilon^{2/3})`$. If $`A^{2L+1}r_0\le c`$, then for all $`|t|\le\dots`$"
New: "Let $`r_0`$ be **any** number with $`r_0\ge\max(\kappa_L,\ C\varepsilon^{2/3})`$ and $`A^{2L+1}r_0\le c`$. Then for all $`|t|\le\dots`$" (The proof gives exactly this; nothing else changes. In 2.6 delete "the proof allows this, since only …".)

**S-2. Corollary 1.3 (l. 180): the bootstrap in 2.4 with the factor 2.**
Old: "as $`|J|^2_{\ell^2(ℤ)}=2|J|^2_{\ell^2(ℕ)}`$, the rest of the proof is unchanged."
New: "Now $`|J(0)-J^*|^2_{\ell^2(ℤ)}\le2r^2`$. We keep $`𝒰`$ (radius $`\frac32r`$ in $`\ell^2(ℤ)`$; $`\sqrt2<\frac32`$) and (2.1), and choose the constant in $`r_0`$ larger and $`c`$ smaller, so that each of the two error terms in (2.7) is $`\le\frac1{16}r^2`$. Then $`|J(t)-J^*|^2\le\frac{17}8r^2<\frac94r^2`$ and the bootstrap closes; in 2.5 $`|J(t)-J(0)|\le3r`$. Since $`k\cdot J^*=k^s\cdot J^*|_{ℕ}`$, the alternative of Lemma 2.1 holds with the same $`K`$." Also: oddness of $`\Phi^{-1}(u)`$ uses that the $`\chi_j`$ are even **and gauge invariant** (factor $`-1`$).

**S-3. Corollary 1.2 (l. 45–47) in the form which contains Bambusi's class of data.**
New statement: "*Let $`|u_n(0)|\le K_ae^{-a|n|}`$ for all $`a>0`$, $`n`$ (no factor $`\varepsilon`$), and $`\|u(0)\|_1\le\varepsilon`$. Then for every $`M`$ there are $`\delta,C,\varepsilon_0>0`$ with $`\sum\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}`$ for $`|t|\le\varepsilon^{-M}`$, $`\varepsilon\le\varepsilon_0`$.*"
Proof: take $`L=\lceil(2+\vartheta)\log(1/\varepsilon)/(2a)\rceil`$. Then $`\kappa_L\le C\varepsilon^{-2}e^{-2aL}\le C\varepsilon^\vartheta`$, $`\tau_L\le C\varepsilon^\vartheta\log^2(1/\varepsilon)`$, $`A^{2L+1}r_0\le C\varepsilon^{\vartheta-(2+\vartheta)\log A/a}`$ with $`r_0=C\varepsilon^{\vartheta}`$; the exponent is positive if $`a>(1+2/\vartheta)\log A`$, and $`a`$ is free. The time is $`\ge\varepsilon^{-M}`$ for small $`\vartheta`$ as before. (l. 47: "entire functions" means $`2\pi`$-periodic entire functions.)
In Section 6 (l. 529) add: for Bambusi's weights his times are longer than every power, so Theorem 1 contains his result only for power times.

**S-4. Regularity of the elements of $`ℱ(d,q)`$ (l. 135–140, 158).** Add after (2.3):
"The map $`J\mapsto(k\cdot J)_{k\inℛ_K}`$ is linear and bounded from $`\ell^2(ℤ)`$ to $`\ell^\infty(ℛ_K)`$ with norm $`\le K`$. By (2.1) $`v\mapsto(1/k\cdot J(v))_{k\inℛ^*}`$ is real analytic from $`𝒰`$ to $`\ell^\infty(ℛ^*)`$. The functions in $`ℱ(d,q)`$ and their vector fields are compositions of this map with bounded multilinear maps on $`(H^1)^{2d}\times\ell^\infty(ℛ^*)^q`$. So they are real analytic on $`𝒰`$ with values in $`ℂ`$ and $`H^1`$, respectively, and the Jacobi identity holds."

**S-5. (2.3), l. 140.** Old: "times $`\pm\sum_lk_l(\dots)`$". New: "times $`\pm i\sum_lk_l(\dots)`$".

**S-6. l. 111.** Old: "This is the only place where convexity enters: $`h_0`$ is …". New: "In the proof of Theorem 1 the definiteness of $`h_0`$ is used here and in (2.4) (the frequencies of $`h_0`$ are $`-\lambda J_n`$ up to a common constant); in the proof of Theorem 2 it is used in Step 4."

**S-7. l. 117.** Add: "Vectors $`k\inℛ_K`$ supported outside $`[-L,L]`$ satisfy $`k\cdot J^*=0`$ and never produce a divisor; for the others the part outside $`[-L,L]`$ is controlled in (2.1) by the full $`\ell^2(ℤ)`$ norm of $`J(v)-J^*`$."

**S-8. Corollary 1.1 (l. 42–43, 176).** Add "$`\varepsilon_0`$ depends on $`M,N,a,K_0,\lambda,C_0`$". Delete "We may assume $`M>4`$". When $`\varepsilon`$ is replaced by a multiple, $`M`$ is increased slightly (it stays $`<2N+4`$).

**S-9. (0.6), definition of $`M_c(a)`$ (l. 65–66).** "$`=o(\varepsilon^2)`$" means: for each fixed $`F`$, uniformly over the data of the class. Justification of (0.6), to be added: *Lower bound.* Let $`N`$ be the largest integer with $`6\sqrt5N<e^a`$; if $`N\ge1`$, Corollary 1.1 gives $`M_c(a)\ge2N+4\ge e^a/(3\sqrt5)`$; otherwise Theorem 2 with $`s=2`$ (see S-11) gives $`M_c(a)\ge4>e^a/(3\sqrt5)`$. So the lower bound holds for all $`a>0`$ with $`c=1/(3\sqrt5)`$. *Upper bound.* In Theorem 3 replace $`\varepsilon`$ by $`\varepsilon/C(a)`$: the data satisfy $`\sum|u_n(0)|e^{a|n|}\le\varepsilon`$, the change of $`|u_4|^2`$ is $`\ge\varepsilon^2/(20C(a)^2)`$, and $`T\le(C(a)/\varepsilon)^{M}\le\varepsilon^{-M-\delta}`$ for every $`\delta>0`$ and small $`\varepsilon`$.

**S-10. Strengthening of Theorem 1 (not needed anywhere).** Theorem 1 holds with $`r_0\ge\max(\kappa_L,C\varepsilon)`$ and $`|t|\le c\,r_0^{2N+1}\varepsilon^{-2N-4}`$. Reason: for $`k\inℛ^*`$, $`v\in𝒰`$ one has $`|k\cdot(J(v)-J^*)|\le\frac32Kr<\frac34|k\cdot J^*|`$, so $`\rho_k=k\cdot J^*/k\cdot J(v)`$ is bounded by $`4`$, and $`\partial_{\bar v_l}\rho_k=-\rho_kk_lv_l/(k\cdot J)`$. If such factors are allowed in $`ℱ(d,q)`$, all gradings remain valid, and $`\{Q,\chi_j\}`$ has $`q\le2(j-1)`$ denominators instead of $`2j-1`$. Hence $`|\widetilde Q-Q|\le C\eta`$, $`|\{\widetilde Q,h\}|\le C\eta^{N+1}r^{-(2N-1)}`$, and (2.7) closes for $`r_0\ge C\eta^{1/2}`$. In Corollary 1.2 every $`\delta<1`$ is then admissible, and $`\delta>1`$ is impossible in general (one resonant sextuple gives a pendulum with oscillation $`\sim\eta^{1/2}`$).

**S-11. Strengthening of Theorem 2: $`s=2`$ is allowed, uniformly for $`\|u(0)\|_1\le\varepsilon`$.** (Replaces the Remark on compact sets, l. 212.) *Claim:* let a resonant sextuple have $`\kappa_n\ne0`$ for an index with $`|n|>B\ge15`$. Then at least three of its indices exceed $`B_1=\sqrt{B+1}-1`$ in modulus. *Proof.* Note $`B_1^2+2B_1=B\ge5B_1`$. If only one index is large, this contradicts momentum. If exactly two are large and on the same side, this contradicts $`n^2+q^2\le3B_1^2`$ after cancellation; if they are on opposite sides, then $`n-q=\alpha`$, $`n^2-q^2=\beta`$ with $`|\alpha|\le4B_1`$, $`|\beta|\le2B_1^2`$; $`\alpha=0`$ gives $`\kappa_n=0`$, and $`\alpha\ne0`$ gives $`|n|\le B_1^2+2B_1=B`$. $`\square`$ By momentum the two largest indices are comparable, hence $`\sum_{|n|>B}\langle n\rangle^2|\{J_n,h_1\}(v)|\le C\|v\|_1^2\,\|v1_{>B_1}\|_{\ell^1}\|v\|_{\ell^1}^3\le CB^{-1/4}`$, and $`\sum_{|n|>B}\langle n\rangle^2|J_n(t)-J_n(0)|\le CS(B^{-1/4}+\eta)`$ for $`|t|\le S\eta^{-2}`$. The modes $`|n|\le B`$ are covered by Theorem 2 with $`s<2`$; let $`\varepsilon\to0`$, then $`B\to\infty`$.

**S-12. l. 535.** Old: "no smallness of tails required". New: "no closeness to a subspace of a fixed dimension required".

**S-13. References to be added in Section 6 (known to us only through abstracts, introductions, the places named here, or citations; to be read before they are quoted for details).**

*Stability.* J. Bourgain, J. Anal. Math. 80 (2000), 1–35: long times, a power of $`\frac1\varepsilon`$, for typical small data, before [BFG]; this is what [BFG, p. 3] and the review Zbl 0964.35143 say. According to the review the paper ends with an example of instability in a space of large finite dimension. J. Bourgain, Ergodic Theory Dynam. Systems 24 (2004), 1331–1357: according to arXiv:2610.29307v1, Section 1.1, and arXiv:2310.16476v2, p. 4, formula (2.14) there suggests the time $`\exp(c\,\ell^2/\log\ell)`$, $`\ell=\log\frac1\varepsilon`$, for exponentially decaying data and independently variable frequencies. J. Bernier, N. Camps, B. Grébert, Z. Wang, arXiv:2310.16476v2, DCDS 44 (2024), 3398–3442: they call a result "valid for any small initial condition" by convexity desirable. B. Yu, Y. Li, arXiv:2512.16299v3: a non-local Schrödinger equation with the frequencies $`n^2`$, without external parameters, by rational normal forms, for data outside an exceptional set of small relative measure; so not for all data. B. Yu, Y. Li, arXiv:2610.29307v1: all small data, but under non-resonance conditions on the linear frequencies which the frequencies $`n^2`$ violate; also two constructed non-local equations with unstable solutions.

*Further results on perturbed integrable equations, at and beyond the time (size of the perturbation)$`^{-1}`$, for data near finite dimensional tori.* G. Huang, arXiv:2610.34601v3 (KdV, finite gap tori which may be resonant; times $`T_0/\varepsilon`$, and $`c\,\varepsilon^{-1}\log\frac1\varepsilon`$ if the distance to the torus is at most $`C\varepsilon^\kappa`$; a Sobolev bound along the solution is assumed); S. Kuksin, *Three theorems on perturbed KdV* (2008), Theorem 2, as quoted by Huang (KdV, data with finitely many open gaps and small $`L^2`$ norm; times $`\varepsilon^{-1}`$, and $`\varepsilon^{-a}`$ with some $`a>1`$); T. Kappeler, R. Montalto, arXiv:2009.02721v2 (KdV, data at distance $`\varepsilon`$ from finite gap tori with Diophantine and Melnikov conditions; times of order $`\varepsilon^{-2}`$); D. Bambusi, P. Gérard, arXiv:2312.02833v1, Math. Z. 307 (2024) (Benjamin–Ono near finite gap tori; exponentially long times).

*Stability for all data as an open or doubtful question.* G. Huang, S. Kuksin, arXiv:1309.1597v2, Problem 4.18 (perturbed KdV, all "smooth" initial data); J. Bernier, N. Camps [BC], after Theorem 1.3 (quoted in Section 6).

*The method of Section 4 is not new.* Drifting orbits by minimization of an action go back to U. Bessi (Nonlinear Anal. 26 (1996), 1115–1135; Nonlinearity 10 (1997), 763–781) and J. Mather. The version with the Jacobi metric and with corners on prescribed sections is that of V. Kaloshin, M. Levi, M. Saprykina, arXiv:1104.0580v1, Section 2.2. A small coupling which depends on slow phases is used by M. Berti, P. Bolle, arXiv:math/0103065v1, Section 1. For instability with about $`\log\frac1\varepsilon`$ degrees of freedom see Bourgain and Kaloshin (quoted in Section 6), described in the introduction of A. Bounemoura, arXiv:1006.2296v2. The complete list, with what was read, is in Sections 12 and 13 of the continuation of this note (*Longer times for all small data, …*).

As far as we can see, none of these papers contains Theorem 1, 2 or 3.

## B. Section 4

**T-1. What is refuted (after Theorem 3, l. 59–66; Section 5, l. 512, 520).** Add after Theorem 3:
"The profile $`u(0)/\varepsilon`$ of the unstable solution depends on $`\varepsilon`$: about $`5m`$ modes are excited, $`m\sim\log(1/\varepsilon)`$, and their phases come from a minimization. So Theorem 3 refutes stability *uniformly on the class* $`\{\sum|u_n(0)|e^{a|n|}\le C\varepsilon\}`$. It says nothing about data $`\varepsilon v_0`$ with one fixed analytic profile $`v_0`$, $`\varepsilon\to0`$, and a threshold which depends on $`v_0`$."
Section 5, "Settled", item 2: insert "uniformly on the class". "Not settled": add the case of a fixed profile. (For this case see now `NOTE-PART-4-3.md`, Theorems 9 and 9′.)

**T-2. The number $`D`$ in Lemma 4.7 and Step 1 of 4.10 (l. 243, 400–408, 465–466).** Lemma 4.7 needs one fixed number: put $`D_1:=2D_*+1`$ and write $`D_1`$ instead of $`D`$ in Lemma 4.7 and in Step 1. The conditions on $`M_1`$, collected: (i) $`M_1\ge3D_1`$; (ii) $`C/(\kappa\ell)\le\kappa^{2D_1}`$ (needed in order to apply Lemma 4.7(b) to the changed directions); (iii) $`\kappa^{-D_1-1}\ell^{-1/3}\le\rho_Q^2`$; (iv) $`C\kappa^{-D_1-1}\ell^{-1/3}+C\kappa^{-D_1}(\kappa\ell)^{-1/2}+C/(\kappa^2\ell)\le\frac12c_4\epsilon_0\sqrt\mu`$. All of them hold for $`M_1=D`$ large.

**T-3. Order of the choices (l. 229, 274–278, 297).** Add in 4.1: "The order of the choices is: $`D_*`$ (depends only on Lemma 4.1(b) and (W4)), then $`\beta=\beta_1B`$ — so $`\beta_1`$ is an absolute constant, fixed before $`a`$ and $`\varepsilon`$, and $`F`$ is one fixed function —, then the absolute constants $`c_4,c_6`$, then $`M_1`$, then $`m_0(B,\lambda)`$. For instance $`D_*=20B`$, $`\beta=50B`$, $`D_1=40B+1`$, $`M_1=300B`$ are admissible for all $`B\ge2`$." ((4.11) needs $`2D_*>8.4B+54.45`$; reader T checked all exponent inequalities of 4.4–4.11 for these values. Then $`M=28000B+1043`$.)

**T-4. The constant $`C_3`$ (l. 384, 408).** Fix $`C_3:=2C+1`$ with the constant $`C`$ of (4.16) *before* Lemma 4.6; $`m_0`$ depends on it.

**T-5. (1.1), l. 81.** Add: "Here $`C_d\le C^d`$, by the algebra property of $`H^1`$; so the series $`\sum F_{2j}`$ and $`\sum P_{2j}`$ and their vector fields converge on a ball of $`H^1`$."

**T-6. Use of Lemma 1.1 in 4.1 (l. 233).** Old: "Let $`\Phi`$ be the map of Lemma 1.1 for $`H_\lambda`$ with $`n_0=2`$: it is the time one map …". New: "Let $`\Phi`$ be the map constructed in the proof of Lemma 1.1 for $`F=0`$ and $`n_0=2`$: it is the time one map of one real $`\chi\in𝒫_2`$, $`|\chi|\le\frac{|\lambda|}2`$, …". Add: "$`F`$ is real, because $`\chi,P,R_6`$ are real."

**T-7. Corollary 4.9 (l. 501–503): normalization.** In Pöschel's framework the statements concern $`\|z\|_p\le1`$, and his assumption on $`X_{ℱ}`$ concerns a fixed ball; our data have $`\|z(0)\|_1\le K(a)`$ with a large $`K(a)`$. Replace $`z`$ by $`z/K`$ and $`\epsilon`$ by $`K^2\epsilon`$, $`K=K(a)`$. The Hamiltonian keeps its form, $`X_{ℱ}=O(\epsilon^6)`$, and the conclusion becomes: there is a solution with $`\|z(0)\|_1\le1`$, $`|z_k(0)|\le e^{-ak}`$ and $`|I_4(T)-I_4(0)|\ge c(a)>0`$ for some $`0<T\le\epsilon^{-M}`$, with $`c(a)=0.08/K(a)^2`$ — instead of $`0.08`$.

**T-8. Lemma 4.3(c), l. 334.** Add: "For $`v^\circ=0`$ the claim is trivial ($`ℒ\ge0=ℒ^\circ`$). Let $`v^\circ\ne0`$."

**T-9. Lemma 4.8 for $`S_e^-`$ (l. 425).** Add at the end of the proof: "For $`S_e^-(g)`$ let $`\gamma`$ be a near-minimizer from $`\Pi_l`$ to $`g`$, $`\mathsf d=|q-\pi l|`$, $`t_1`$ with $`\mathsf d(t_1)^2\ge\delta'`$, and $`t_2<t_1`$ the last time before $`t_1`$ with $`\mathsf d(t_2)=\frac12\mathsf d(t_1)`$. If $`\Lambda(t_1)-\Lambda(t_2)>C_5/\mu`$, let $`\tilde q=\pi l`$ as long as $`\Lambda\le\Lambda(t_1)-1`$ and let $`\tilde q`$ be affine in $`\Lambda`$ from there to $`q(t_1)`$. Lemma 4.3(c),(d) are pointwise in $`v`$ and do not use reversibility, so the same estimates result." In the claim (l. 434) "$`\mathsf d(t_1)>0`$" follows from $`\mathsf d(t_1)^2\ge\delta'`$ and can be deleted.

**T-10. l. 282.** Old: "By Lemma 4.1 $`J^0\perpℍ`$." New: "By Lemma 4.1 $`J^0\perp V\oplus U`$, and $`J^0\cdot k_P=-1+3-3+1=0`$; so $`J^0\perpℍ`$."

**T-11. Step 3 of 4.10 (l. 474).** Replace "in particular it is minimal between any two of its points which are close to each other." by "in particular every sufficiently short arc of $`\hat\gamma`$ is minimal between its end points: by (4.12) a curve between the end points of an arc of length $`\delta'`$ on which $`ℒ`$ has a smaller value than on this arc has Euclidean length at most $`2\delta'`$; if the arc is replaced by this curve, the new curve is uniformly close to $`\hat\gamma`$ for small $`\delta'`$."

**T-12. l. 486.** The unit vector chosen there is the fixed vector $`e_0=e(0)`$ of 4.10; the direction $`e_l`$ in (4.20) with $`l=0`$ is that of $`X(g_1)-X(g_0)`$, which differs from it by at most $`C/(\kappa\ell)`$ (see (4.19)). Write $`\bar e`$ for the fixed vector.

**T-13. Constants in Theorem 3.** $`C_0`$ and $`F`$ depend on $`\lambda`$. With $`B=\lfloor e^{20a}\rfloor+2`$ in (4.5) (instead of $`\max(2,\lfloor e^{20a}\rfloor+1)`$) the constant $`C(a)`$ is locally bounded in $`a`$.

**T-14. Nature of the perturbation (l. 63).** Add: "$`F`$ contains the term $`-R_6\circ\Phi^{-1}`$, which cancels all higher order normal form terms of the cubic NLS; $`H_\lambda+F`$ is conjugate to the resonant model $`\Lambda+Z_4+P`$. This is why nothing follows for local nonlinearities."

**T-15. l. 511–512.** Explain: "form (a)" = for every $`M`$ the actions change by $`o(\varepsilon^2)`$ up to $`|t|\le\varepsilon^{-M}`$; "form (b)" = data for which the action of a low mode changes by a fixed fraction of $`\varepsilon^2`$ within a time $`\varepsilon^{-M}`$; "weak topology" = convergence of each single action.

**T-16. Notation used twice** (no consequence for the proofs): $`\varepsilon_0`$ (threshold) and $`\epsilon_0`$ (coupling); $`g`$ (the action $`J_s`$ and points $`g,g_l`$); $`𝒜`$ (set of modes, length functional); $`\Lambda`$ (linear Hamiltonian, arc length in Lemma 4.8); $`H`$ (Hamiltonian, displacement bound in Lemma 4.7); $`R`$ (remainder, radius); $`\kappa`$ (harmonic in Sections 1–3, $`B^{-m}`$ in Section 4); $`a`$ (width, index of $`Y_a`$).

## C. Status

With these corrections both readers accept the text: S — Theorem 1, Corollaries 1.1–1.3, Theorem 2 and the lower bound in (0.6) correct; T — Theorem 3 and Corollary 4.9 correct. Their numerical tests (algebra of the classes and of Lemma 2.2 in exact arithmetic; excess functions in the true chain geometry; a reduced model with 1500 crossings) agree with the text.

# Part 2. Further corrections from the two audits

They are listed with their full text in the audits; the numbers are those of the audits.

* *Audit 1, F1* (proof of Corollary 1.3) is the same point as S-2 above.
* *Audit 1, F2.* Source of the question: J. Bourgain, *Quasi-periodic solutions of Hamiltonian evolution equations*, in: Stochastic Processes and Functional Analysis, Lect. Notes Pure Appl. Math. 186 (1997), 17–38.
* *Audit 1, F3 and F4* (credit). That typical small data are stable for all power times was first proved by J. Bourgain, J. Anal. Math. 80 (2000), 1–35. The theorem on data close to finite dimensional subspaces is Bambusi's; Pöschel gave a simpler proof. Bambusi's Corollary 1.4 already covers all small data in the spaces with weights $`e^{\beta k^\alpha}`$, $`\alpha>1`$, for times longer than every power of $`1/\varepsilon`$; for the weights $`e^{kg(k)}`$ with $`g(k)/\log k\to\infty`$ he announces a result without proof. New in Corollary 1.2 is the step to all entire data, for power times.
* *Audit 1, F5* (references on instability and on the variational method) gives the literature that should be compared: Kuksin, Problems 7.5 and 7.6 of *Fifteen years of KAM for PDE*, which Theorem 3 does not touch; Bernier–Camps, arXiv:2402.04122, and Bernier–Camps–Grébert–Wang, arXiv:2310.16476, where failure was expected; Bourgain–Kaloshin (2005); Bourgain (2004); Faou–Grébert (2013), where all small data analytic in a strip are stable for a typical convolution potential; Bounemoura, arXiv:1006.2296; Yu–Li, arXiv:2610.29307; Kaloshin–Levi–Saprykina, arXiv:1104.0580; Giuliani–Guardia, arXiv:2204.10602.
* *Audit 1, F6* (scope). The data in Theorem 3 depend on $`\varepsilon`$; for one fixed analytic profile nothing is claimed (see T-1). The positive results concern power times, not exponentially long times. Theorem 3 uses non-local perturbations.
* *Audit 2, F1.* In Lemma 4.7(c) the condition $`\kappa^{-D-1}\ell^{-1/3}\le\rho_Q^2`$ belongs to the hypotheses of both claims.
* *Audit 2, F2 to F5* are optional explanations; F3 and F4 are the same points as T-9 and T-7 above.
