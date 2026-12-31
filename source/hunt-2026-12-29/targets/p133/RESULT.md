*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). This is version 2 of the text (sha256 676a0c3d9853909ce20df310e79b96672137eb5640179032a0679523056740c5) with this heading; later on the same day the corrections C40 and C41 (the second half of the question: Sections 0 and 10 and the references) were inserted, and nothing else was changed. An independent AI agent audited Sections 1 to 5, 7 and 8 and the statements about the literature (`AUDIT.md`): every theorem there is correct. The proofs are unrefereed and have not been checked by a human.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

**Not audited:** Section 6 (Theorem 3, computer-assisted; its programs, data and detailed texts are in the folder `cert/`, which was added later), Corollary 4(c), and Appendices A and B (Theorem 9, Corollary 10, Theorem 11). A revised text of the appendices was audited later: `NOTE-TWO-FURTHER-THEOREMS.md`, `AUDIT-TWO-FURTHER-THEOREMS.md`. The result recorded in this collection does not use any of these parts.

**Corrections.** The author's own list with old and new text is `CORRECTIONS.md`; the findings of the audit are F1 to F11 in `AUDIT.md`. The most important ones:

1. *Scope.* The question "is the concentrated mass of the form k‖Q‖², k = 1, 2, …?" is known to us only from Barbu, Röckner and Zhang (arXiv:2210.17010, p. 3) and from Röckner, Su and Zhang, who attribute it to Bourgain's article *Problems in Hamiltonian PDE's* (GAFA 2000); we have not seen that article beyond its first two pages. The answer concerns this form only. It does not contradict the conjecture of Merle and Raphaël that every blow-up point carries at least the mass ‖Q‖². The solutions used here are special and explicit, and they must be expected to be unstable; nothing is said about generic or stable blow-up.
2. *Summary, last paragraph.* "These masses are not integer multiples of ‖Q‖²" is proved for the masses M(W_m) of Theorem 1 for all m outside a set of density zero, not for every bound state.
3. *Credit.* The one-point solutions (2.1) with an arbitrary bound state are classical (Merle 1990, pp. 224–225; Cazenave's book, Remark 6.7.3, after Weinstein); Merle's own result is the construction with k points. Approximate masses that are visibly not integer multiples of ‖Q‖² have been in print since 2005 (Fibich, Gavish and Wang, Physica D 211 (2005), Section 5.3; Alexandrescu, Montesinos and Pérez-García, Phys. Rev. E 75 (2007), 046609; Fibich and Gavish 2008, Table I). New, as far as we could find, is a proof. Lemma 4.1 and (4.4) are due to Fibich and Gavish. Mizumachi's error bounds give even M_m = 8√3πm + O(1/m).
4. *Corollary 5.* Merle's theorem is stated for radial profiles. `CORRECTIONS.md`, C1, contains a complete proof for arbitrary bound states; the audit confirms (F7) that Merle's own proof works for them.
5. *Spectral Property.* It is no longer "unproved": there are numerically assisted proofs for d = 2, 3, 4 (Fibich, Merle and Raphaël 2006) and for 5 ≤ d ≤ 10 (Yang, Roudenko and Zhao 2018). No proof here uses it.
6. The label "Verdict: PARTIAL-CLAIM" and the words "proposed in the task" (Section 5) belong to an internal task description.

`AUDIT.md`, Section 5, also contains a half-page proof of the lower bound in Theorem 2, which can replace Lemmas 4.2 and 4.3 and Sections 4.6 and 4.7.

---

# P133. Concentrated mass at blow-up for the L²-critical NLS: not quantised in units of ‖Q‖² in any dimension d ≥ 2

Version of 30 December 2026. Status of the proofs: checked by agents of the author, not by an external referee.

## 0. Summary

**Verdict: PARTIAL-CLAIM.** The first half of the question ("is the concentrated mass of the form k‖Q‖<sub>2</sub><sup>2</sup>, k ∈ ℤ<sub>+</sub>?") is answered in the **negative for every dimension d ≥ 2**, with data in the Schwartz class. Dimension one (for this first half) and the refined question (is every concentrated mass a sum of masses of bound states?) remain open. The second half (stability of the Bourgain–Wang solutions for data in sets of finite codimension) is not treated in this text. Two separate notes prove statements of this kind for d = 1 and d = 2, the two dimensions of [BW]; for d = 2 the proof is computer-assisted at one point. See Section 10.4.

* **Theorem 1** (every d ≥ 2, no computer). For all large integers m there are bound states $`W_m=e^{im\theta}R_m`$, R<sub>m</sub> > 0, with $`\|W_m\|_2^2=c_d\,m+c_d'/m+o(1/m)`$ and c′<sub>d</sub> > 0. They are Schwartz functions if 2m/d is an integer.
* **Theorem 2** (d = 2, no computer, elementary). For every integer m ≥ 1 there is a vortex state $`W_m=e^{im\theta}R_m(r)`$ with $`8\sqrt3\,\pi m<\|W_m\|_2^2\le 8\sqrt3\,\pi m/(1-\frac1{3m^2})`$.
* **Theorem 3** (d = 2, 3, 4, computer-assisted, each part checked by two independent programs). Explicit examples. For d = 2: real radial bound states with 1, 2, 3 zeros have masses 6.5954…, 16.7377…, 31.3960… times ‖Q‖<sub>2</sub><sup>2</sup>, and vortex states with m = 1, 2, 3, 4 have masses 4.1277…, 7.6705…, 11.3173…, 14.9992… times ‖Q‖<sub>2</sub><sup>2</sup>. For d = 3 and d = 4: real radial bound states with 1, 2 zeros have masses 7.4266…, 24.0415… and 7.0802…, 25.4715… times ‖Q‖<sub>2</sub><sup>2</sup>.
* **Corollary 4** (the answer). A sequence Cm+ε<sub>m</sub> with 0 < ε<sub>m</sub> → 0 cannot stay in a lattice. So for every d ≥ 2 and "almost every" m the explicit pseudo-conformal solution built on W<sub>m</sub> concentrates at one point a mass that is not an integer multiple of ‖Q‖<sub>2</sub><sup>2</sup>; no numerical value of ‖Q‖<sub>2</sub><sup>2</sup> is needed. The same holds with ‖Q‖<sub>2</sub><sup>2</sup> replaced by any other unit q > 0, and with finitely many arithmetic progressions instead of one.
* **Theorem 9 and Corollary 10** (d ≥ 4, no computer, Appendix A). There is a second family, with two angular momenta, whose masses are $`c\,m_1m_2+c'(\frac{m_1}{m_2}+\frac{m_2}{m_1})+o(1)`$, c′ > 0. Hence for d ≥ 4 the masses that are concentrated at one point by Schwartz data are *dense modulo q* for every unit q > 0.
* **Theorem 11** (d = 2, Appendix B; uses a theorem of Lin and Zeng). For *every* bound state W and an infinite-dimensional set of functions z<sup>\*</sup> there are blow-up solutions with $`|u(t)|^2dx\rightharpoonup M(W)\delta_0+|z^*|^2dx`$ (analogues of the Bourgain–Wang solutions).
* **Corollary 5** (with Merle's theorem of 1990). The total masses concentrated at finitely many points are asymptotically dense in [0,∞).

That bound states other than Q give larger concentrated masses is due to Merle (1990) and is stated explicitly by Merle and Raphaël (2005). New here, as far as we could find, is the proof that these masses are not integer multiples of ‖Q‖<sub>2</sub><sup>2</sup>.

---

## 1. The question and the results

### 1.1 Notation

d ≥ 1, p = 1+4/d,

```math
i\partial_tu+\Delta u+|u|^{p-1}u=0,\qquad x\inℝ^d,\qquad\text{(NLS)}
```
```math
-\Delta W+W=|W|^{p-1}W,\qquad W\in H^1(ℝ^d;ℂ),\ W\ne0.\qquad\text{(BS)}
```

A solution of (BS) is called a *bound state*, $`M(W)=\|W\|_{L^2}^2`$ is its *mass*. Q is the ground state, the unique positive radial solution of (BS). $`\Sigma=\{f\in H^1:|x|f\in L^2\}`$; 𝒮 is the Schwartz space; ‖·‖ without index is the L<sup>2</sup> norm. "|u(t)|<sup>2</sup>dx ⇀ ν" means $`\int\varphi|u(t)|^2dx\to\int\varphi\,d\nu`$ for every bounded continuous φ.

**Definition.** ℳ<sub>d</sub> is the set of all M > 0 for which there is a solution $`u\in C([0,1);H^1(ℝ^d))`$ of (NLS) with u(t) ∈ 𝒮(ℝ<sup>d</sup>) for all t ∈ [0,1), ‖∇u(t)‖ → ∞ and $`|u(t)|^2dx\rightharpoonup M\delta_0`$ as t → 1.

So ℳ<sub>d</sub> contains only masses which are concentrated *at one point*, by *Schwartz* data, with *no* residual mass.

### 1.2 The question

Barbu, Röckner and Zhang write ([BRZ], p. 3): "In [10], Bourgain raised an open problem on the quantization property of blow-up solutions, namely, whether the concentration of mass is of the form $`k\|Q\|^2_{L^2}`$, k ∈ ℤ<sub>+</sub>." The same sentence is in [RSZ], pp. 519–520. Reference [10] there is J. Bourgain, *Problems in Hamiltonian PDE's*, GAFA 2000, Special Volume, Part I, 32–56. We had access only to the first two pages of that article, which do not contain the question. So we cannot say whether Bourgain's text has a restriction on d or on the class of data; we treat the question as quoted. (The reports in the literature are not uniform: Cao, Su and Zhang ([CSZ], p. 2) speak of "The famed mass quantization conjecture, posed by Bourgain [6] and Merle-Raphaël [43]", in which each bubble "concentrates a mass of no less than $`\|Q\|^2_{L^2}`$"; there is no integer in this version, and our examples do not contradict it.) In [BW], p. 198, Bourgain and Wang write (every d): "one believes that the L<sup>2</sup>-mass going into the blowup is quantized and the blowup solution looks like a superposition of finitely many solutions blowing up at single points", without a formula.

### 1.3 Results

Write $`x=(\rho e^{i\theta},z)\inℝ^2\timesℝ^{d-2}`$ for d ≥ 2 (no z if d = 2).

**Theorem 1.** *Let d ≥ 2. Let U be the positive radial solution of $`-\Delta U+\frac32U=U^{p}`$, p = 1+4/d, on ℝ<sup>d−1</sup>, and $`c_d=2\sqrt2\,\pi\int_{ℝ^{d-1}}U^2`$. There are m<sub>d</sub> ∈ ℕ and a constant $`c_d'\ge c_d/12>0`$ such that for every integer m ≥ m<sub>d</sub> equation (BS) has a solution*

```math
W_m(x)=e^{im\theta}R_m(\rho,|z|),\qquad R_m \text{ real},\quad R_m>0 \text{ for }\rho>0,
```
```math
M(W_m)=c_d\,m+\frac{c_d'}{m}+o\Big(\frac1m\Big)\qquad(m\to\infty).
```

*If 2m/d is an integer, then W<sub>m</sub> ∈ 𝒮(ℝ<sup>d</sup>).*

(An exact formula for c′<sub>d</sub> is (5.15). For d = 2: c<sub>2</sub> = 8√3 π.)

**Theorem 2.** *Let d = 2. For every integer m ≥ 1 equation (BS) has a solution $`W_m=e^{im\theta}R_m(r)\in𝒮(ℝ^2)`$ with R<sub>m</sub> > 0 on (0,∞) and*

```math
8\sqrt3\,\pi\,m\;<\;M(W_m)\;\le\;\frac{8\sqrt3\,\pi\,m}{1-\frac1{3m^2}} .
```

**Theorem 3 (computer-assisted).** *(a) Let d = 2. There are real radial solutions $`W^{(k)}\in𝒮(ℝ^2)`$ of (BS), k = 1, 2, 3, with exactly k zeros in 0 < |x| < ∞, such that*

```math
\begin{aligned} 11.7008965245596538<\ &\|Q\|^2<11.7008965245596540,\\ 6.5954672032902371<\ &M(W^{(1)})/\|Q\|^2<6.5954672032902372,\\ 16.737700226115059<\ &M(W^{(2)})/\|Q\|^2<16.737700226115061,\\ 31.3960625441374<\ &M(W^{(3)})/\|Q\|^2<31.3960625441386. \end{aligned}
```

*(b) Let d = 2. For m = 1, 2, 3, 4 there is a solution $`W^{[m]}=e^{im\theta}R^{[m]}(r)\in𝒮(ℝ^2)`$ of (BS) with R<sup>[m]</sup> > 0 on (0,∞) and*

```math
\begin{aligned} 4.1277477973<\ &M(W^{[1]})/\|Q\|^2<4.1277477974,\qquad& 7.6705294781<\ &M(W^{[2]})/\|Q\|^2<7.6705294782,\\ 11.3173706549<\ &M(W^{[3]})/\|Q\|^2<11.3173706550,& 14.9992110005<\ &M(W^{[4]})/\|Q\|^2<14.9992110006. \end{aligned}
```

*(c) Let d ∈ {3,4}. There are real radial solutions $`W_{d,k}\in C^2(ℝ^d)`$ of (BS), k = 1, 2, with exactly k zeros in 0 < |x| < ∞, which decay exponentially together with their derivatives of order ≤ 2, and*

```math
\begin{aligned} d=3:\quad 7.42667534<\ &M(W_{3,1})/\|Q\|^2<7.42667535,\qquad& 24.0415833<\ &M(W_{3,2})/\|Q\|^2<24.0415834,\\ d=4:\quad 7.08025244<\ &M(W_{4,1})/\|Q\|^2<7.08025245,& 25.4715856<\ &M(W_{4,2})/\|Q\|^2<25.4715857. \end{aligned}
```

*In particular none of these quotients is an integer.*

**Corollary 4 (answer to the question for d ≥ 2).** *Let d ≥ 2, N = d/gcd(d,2). Let M<sub>m</sub> = M(W<sub>m</sub>) with W<sub>m</sub> from Theorem 1, or from Theorem 2 if d = 2.*

*(a) M<sub>m</sub> ∈ ℳ<sub>d</sub> for every m ∈ Nℕ with m ≥ m<sub>d</sub> (for every m ≥ 1 if d = 2).*

*(b) For every q > 0 and every finite set F ⊂ ℝ the set of all m ∈ Nℕ with M<sub>m</sub> ∈ F+qℤ has density zero in Nℕ.*

*In particular, for all m ∈ Nℕ outside a set of density zero, M<sub>m</sub> is a mass concentrated at one point by a solution with Schwartz data, and M<sub>m</sub> is not an integer multiple of ‖Q‖<sup>2</sup>. The set ℳ<sub>d</sub> is not contained in any finite union of arithmetic progressions.*

*(c) (Explicit examples; uses Theorem 3.) The masses of the seven states in Theorem 3(a), (b) belong to ℳ<sub>2</sub>, and they are not integer multiples of ‖Q‖<sup>2</sup>. For d = 3, 4 the masses of the states $`W_{d,1},W_{d,2}`$ of Theorem 3(c) are not integer multiples of ‖Q‖<sup>2</sup>; each of them is concentrated at one point, without residual mass, by a blow-up solution u ∈ C([0,1); Σ) of the form (2.1).*

**Corollary 5 (total mass; uses a theorem of Merle).** *Let d ≥ 2 and η > 0. There is X < ∞ such that every interval of length η contained in [X,∞) contains the mass ‖u‖<sup>2</sup> of a solution u of (NLS) with H<sup>1</sup> data which blows up in finite time T and satisfies $`|u(t)|^2dx\rightharpoonup\sum_{i=1}^kM^i\delta_{x_i}`$ as t → T, with finitely many points x<sub>i</sub> and with $`M^i\in\{\|Q\|^2\}\cup\{M_m\}`$.*

For d ≥ 4 there is a stronger statement: ℳ<sub>d</sub> is dense modulo every q > 0 (Theorem 9 and Corollary 10, Appendix A). For d = 2 every mass M(W) is also concentrated by solutions with a non-trivial residual (Theorem 11, Appendix B). Section 8 contains what we can say about d = 1 and about the refined question (Propositions 6, 7, 8).

---

## 2. From bound states to blow-up solutions

This section is well known (Weinstein, Cazenave–Weissler, Merle); we give the computation.

**Proposition 2.1.** *Let d ≥ 1, let W be a bound state with |x|W ∈ L<sup>2</sup>. For t < 0 put*

```math
u_W(t,x)=|t|^{-d/2}\,W\!\Big(\frac x{|t|}\Big)\exp\Big(-\frac{i|x|^2}{4|t|}+\frac i{|t|}\Big).\qquad(2.1)
```

*Then $`u_W\in C((-\infty,0);\Sigma)`$ solves (NLS), $`\|u_W(t)\|^2=M(W)`$, ‖∇u<sub>W</sub>(t)‖ → ∞ and $`|u_W(t)|^2dx\rightharpoonup M(W)\delta_0`$ as t ↑ 0. If W ∈ 𝒮, then u<sub>W</sub>(t) ∈ 𝒮 for all t < 0. Hence W ∈ 𝒮 implies M(W) ∈ ℳ<sub>d</sub>.*

*Proof.* Put λ = |t|, so λ̇ = −1; y = x/λ; $`\Theta=-\frac{|x|^2}{4\lambda}+\frac1\lambda`$. Then $`\partial_t\Theta=-\frac{|y|^2}4+\frac1{\lambda^2}`$, ∇Θ = −y/2, $`\Delta\Theta=-\frac d{2\lambda}`$, and

```math
i\partial_tu_W=e^{i\Theta}\lambda^{-d/2}\Big[\tfrac{id}{2\lambda}W+\tfrac i\lambda y\cdot\nabla W+\tfrac{|y|^2}4W-\tfrac1{\lambda^2}W\Big](y),
```
```math
\Delta u_W=e^{i\Theta}\lambda^{-d/2}\Big[\tfrac1{\lambda^2}\Delta W-\tfrac i\lambda y\cdot\nabla W-\tfrac{id}{2\lambda}W-\tfrac{|y|^2}4W\Big](y).
```

The sum is $`e^{i\Theta}\lambda^{-d/2-2}(\Delta W-W)(y)=-e^{i\Theta}\lambda^{-dp/2}(|W|^{p-1}W)(y)=-|u_W|^{p-1}u_W`$, because $`\frac{dp}2=\frac d2+2`$. The mass is clear. $`\nabla u_W=e^{i\Theta}\lambda^{-d/2}(\lambda^{-1}\nabla W-\frac i2yW)(y)`$, so $`\|\nabla u_W(t)\|\ge\lambda^{-1}\|\nabla W\|-\frac12\||y|W\|\to\infty`$. For bounded continuous φ, $`\int\varphi|u_W(t)|^2dx=\int\varphi(\lambda y)|W(y)|^2dy\to\varphi(0)M(W)`$ by dominated convergence. The remaining statements are obvious (dilations and multiplication by $`e^{ic|x|^2}`$ act continuously on Σ and map 𝒮 to 𝒮). For the last sentence take u(t) = u<sub>W</sub>(t−1), 0 ≤ t < 1. ∎

Since the Cauchy problem is well posed in H<sup>1</sup> (Ginibre–Velo, Kato), u(t) = u<sub>W</sub>(t−1) is *the* maximal H<sup>1</sup> solution with data u<sub>W</sub>(−1), and its blow-up time is 1.

---

## 3. The arithmetic lemma and the proof of Corollary 4

**Lemma 3.1.** *Let C ∈ ℝ and M<sub>j</sub> = Cj+ε<sub>j</sub> for j ≥ j<sub>0</sub>, with ε<sub>j</sub> > 0 and ε<sub>j</sub> → 0. Let q > 0 and let F ⊂ ℝ be finite. Then the set $`J=\{j\ge j_0:M_j\in F+qℤ\}`$ has density zero, i.e. $`\#(J\cap[1,n])/n\to0`$. If C/q is rational, J is finite.*

*Proof.* We may assume F = {f}. Put θ = C/q, δ<sub>j</sub> = ε<sub>j</sub>/q, ϕ = f/q. Then j ∈ J if and only if δ<sub>j</sub> ∈ ϕ−jθ+ℤ.

*θ rational.* The classes ϕ−jθ+ℤ form a finite set. Each class has a unique representative in (0,1]; let κ > 0 be the smallest of these representatives. A *positive* number in one of these classes is ≥ κ. So j ∈ J implies δ<sub>j</sub> ≥ κ, which is possible only for finitely many j.

*θ irrational.* Let 0 < η < ½. For large j we have δ<sub>j</sub> < η, so j ∈ J implies that jθ−ϕ has distance < η from ℤ. By Weyl's theorem the set of these j has density 2η. As η is arbitrary, J has density zero. ∎

The sign condition ε<sub>j</sub> > 0 (or only ε<sub>j</sub> ≠ 0) is essential: for ε<sub>j</sub> = 0 and C ∈ qℤ the conclusion is false. This is why the term c<sub>d</sub>′/m with c′<sub>d</sub> ≠ 0 in Theorem 1 and the strict inequality in Theorem 2 matter: we do not know whether c<sub>d</sub>/‖Q‖<sup>2</sup> is an integer, except for d = 2, where it is 3.7203…

*Proof of Corollary 4 from Theorems 1, 2, 3.* (a) 2m/d ∈ ℤ if and only if m ∈ Nℕ. Then W<sub>m</sub> ∈ 𝒮, and Proposition 2.1 gives M<sub>m</sub> ∈ ℳ<sub>d</sub>. (b) Apply Lemma 3.1 to $`j\mapsto M_{Nj}=(c_dN)j+\varepsilon_j`$. By Theorem 1, $`\varepsilon_j=c_d'/(Nj)+o(1/j)`$ is positive for large j and tends to 0. For d = 2 one can use Theorem 2 instead: $`0<M_m-8\sqrt3\pi m\le 8\sqrt3\pi\,(3m-\frac1m)^{-1}`$. The last two sentences of (b) are the cases q = ‖Q‖<sup>2</sup>, F = {0}, and general q, F (a finite union of arithmetic progressions with different steps is covered, since a finite union of sets of density zero has density zero). (c) Theorem 3 and Proposition 2.1. ∎

**Remark 3.2.** Theorem 2 and the bounds $`q_-<\|Q\|^2<q_+`$ of Theorem 3(a) give $`\frac{8\sqrt3\pi m}{q_+}<\frac{M_m}{\|Q\|^2}<\frac{8\sqrt3\pi m}{(1-1/(3m^2))q_-}`$ for the states W<sub>m</sub> of Theorem 2. For m = 3 this interval is contained in (11.16,11.60). The program `explicit_m.py` checks with ball arithmetic that it contains no integer for all m ≤ 100 except $`m=1,2,4,11,18,43,68,93`$. So for the other m ≤ 100 one needs a computer only for the value of ‖Q‖<sup>2</sup>.

**Remark 3.3.** If c<sub>d</sub> N/q is irrational, the numbers $`M_{Nj}=c_dNj+o(1)`$ are equidistributed modulo q by Weyl's theorem, so ℳ<sub>d</sub> is dense modulo q. This is the case for all q > 0 outside a countable set. For d ≥ 4 Corollary 10 gives density modulo q for every q > 0.

---

## 4. Proof of Theorem 2 (d = 2, all m ≥ 1, no computer)

Here p = 3. For W = e<sup>imθ</sup> R(r), R real, (BS) becomes, with μ = m<sup>2</sup>,

```math
R''+\frac{R'}r-\Big(1+\frac\mu{r^2}\Big)R+R^3=0,\qquad r>0.\qquad(4.1)
```

We treat μ > 0 as a real parameter.

### 4.1 The variational problem

Let 𝒳 be the space of real functions $`f\in H^1_{loc}((0,\infty))`$ for which

```math
D(f)=\int_0^\infty f'^2r\,dr,\qquad H(f)=\int_0^\infty f^2\frac{dr}r,\qquad N(f)=\int_0^\infty f^2r\,dr
```

are finite; put $`F(f)=\int_0^\infty f^4r\,dr`$ and

```math
\Lambda(\mu)=\inf_{0\ne f\in𝒳}\frac{(D(f)+\mu H(f))\,N(f)}{F(f)},\qquad G(\mu)=\frac{\Lambda(\mu)}{\sqrt\mu}.
```

*Pointwise bounds.* Let f ∈ 𝒳. Since H, N < ∞, f tends to 0 along a sequence r<sub>j</sub> → 0 and along a sequence r<sub>j</sub> → ∞. So $`f(r)^2=2\int_0^rff'=-2\int_r^\infty ff'`$, and by Cauchy–Schwarz

```math
\text{(i)}\ f(r)^2\le\int_0^\infty|ff'|dr\le(DH)^{1/2},\qquad \text{(ii)}\ f(r)^2\le\frac2r\int_r^\infty|ff'|\,s\,ds\le\frac2r(DN)^{1/2}.\qquad(4.2)
```

By (i), F ≤ (DH)<sup>1/2</sup> N, so the quotient is $`\ge(D+\mu H)(DH)^{-1/2}\ge2\sqrt\mu`$. Hence $`0<2\sqrt\mu\le\Lambda(\mu)<\infty`$.

### 4.2 Minimisers

**Lemma 4.1.** *For every μ > 0 the infimum Λ(μ) is attained. There is a minimiser $`R\in𝒳\cap C^\infty((0,\infty))`$, R > 0, which solves (4.1) and satisfies*

```math
D(R)+\mu H(R)=N(R)=\tfrac12F(R)=2\Lambda(\mu).\qquad(4.3)
```

*Proof.* The quotient does not change if f(r) is replaced by αf(βr). So there is a minimising sequence with $`D(f_j)+\mu H(f_j)=1=N(f_j)`$ and F(f<sub>j</sub>) → 1/Λ(μ). It is bounded in the Hilbert space 𝒳 (norm<sup>2</sup> D+μH+N); after passing to a subsequence it converges weakly in 𝒳 and, because $`|f_j(r)-f_j(s)|\le|\log(r/s)|^{1/2}`$, locally uniformly on (0,∞), to some f. By (4.2)(i) and $`DH\le\frac1{4\mu}`$, $`\int_0^\delta f_j^4r\,dr\le\frac{\delta^2}{8\mu}`$; by (4.2)(ii), $`\int_A^\infty f_j^4r\,dr\le\frac2AN(f_j)=\frac2A`$. So $`F(f)=\lim F(f_j)=1/\Lambda(\mu)>0`$, while D(f)+μH(f) ≤ 1, N(f) ≤ 1. Hence f is a minimiser and equality holds in both inequalities. |f| is also a minimiser; so let f ≥ 0.

Differentiating the quotient at f in the direction $`\varphi\in C_c^\infty((0,\infty))`$ and using D+μH = N = 1, F = 1/Λ, we get $`\int(f'\varphi'r+\mu f\varphi/r+f\varphi r)dr=2\Lambda\int f^3\varphi r\,dr`$. So f is a weak, hence smooth, solution of $`-(rf')'/r+\mu f/r^2+f=2\Lambda f^3`$. If f(r<sub>0</sub>) = 0, then f′(r<sub>0</sub>) = 0 because f ≥ 0, so f ≡ 0 by uniqueness for the initial value problem; this is impossible. So f > 0, and $`R=\sqrt{2\Lambda}f`$ has all the properties. ∎

For μ = m<sup>2</sup> the function W = e<sup>imθ</sup> R satisfies $`M(W)=2\pi N(R)=4\pi\Lambda(m^2)`$. So we define $`W_m=e^{im\theta}R_m`$ with a minimiser R<sub>m</sub> from Lemma 4.1, and

```math
M(W_m)=4\pi\Lambda(m^2)=4\pi m\,G(m^2).\qquad(4.4)
```

### 4.3 Decay and smoothness

Let μ ≥ 1, and let R be as in Lemma 4.1. We use s = log r; a subscript s means d/ds = r d/dr. Equation (4.1) is

```math
R_{ss}=(\mu+r^2)R-r^2R^3,\qquad r=e^s.\qquad(4.5)
```

*As r → 0: R = O(r<sup>γ</sup>) and R<sub>s</sub> = O(r<sup>γ</sup>) for every γ ∈ (0,√μ).* R is bounded by (4.2)(i), so there is s<sub>0</sub> with R<sub>ss</sub> ≥ γ<sup>2</sup>R for s ≤ s<sub>0</sub>. For η > 0 let $`h=R(s_0)e^{\gamma(s-s_0)}+\eta e^{-\gamma(s-s_0)}`$, so h<sub>ss</sub> = γ<sup>2</sup>h. R−h is negative at s<sub>0</sub> and tends to −∞ as s → −∞; at a positive interior maximum we would have $`0\ge(R-h)_{ss}\ge\gamma^2(R-h)>0`$. So R ≤ h, and η → 0 gives $`R\le R(s_0)e^{\gamma(s-s_0)}`$. On (−∞,s<sub>0</sub>] R is convex, positive and tends to 0 at −∞, so R<sub>s</sub> ≥ 0 and R<sub>s</sub> is increasing there; hence $`0\le R_s(s)\le R(s+1)-R(s)\le R(s+1)`$ for s ≤ s<sub>0</sub>−1.

*As r → ∞: $`R,R'=O(e^{-r/2})`$.* By (4.2)(ii), R<sup>2</sup> ≤ C/r. So $`w=\sqrt rR`$ is bounded and $`w''=\big(1+\frac{\mu-1/4}{r^2}-R^2\big)w\ge\frac14w`$ for r ≥ r<sub>0</sub>. The same comparison gives $`w\le w(r_0)e^{-(r-r_0)/2}`$; w is convex, positive and tends to 0, so w′ ≤ 0 and |w′(r)| ≤ w(r−1). By (4.1) and induction all derivatives of R are O(e<sup>−r/2</sup>).

*Smoothness at 0 for μ = m<sup>2</sup>.* W = e<sup>imθ</sup> R is bounded, $`\int|\nabla W|^2=2\pi(D+m^2H)<\infty`$, and W solves (BS) classically in ℝ<sup>2</sup>∖{0}. It is a weak solution in ℝ<sup>2</sup>: for $`\varphi\in C_c^\infty(ℝ^2)`$ and cut-offs η<sub>δ</sub>(x) = η(x/δ) which vanish near 0 and are 1 for |x| ≥ δ we have $`|\int\varphi\nabla W\cdot\nabla\eta_\delta|\le C\|\nabla W\|_{L^2(|x|\le\delta)}\|\nabla\eta_\delta\|_{L^2}\to0`$, since $`\|\nabla\eta_\delta\|_{L^2(ℝ^2)}`$ does not depend on δ. As $`|W|^2W=W^2\overline W`$ is a polynomial in W, W̅, elliptic regularity gives W ∈ C<sup>∞</sup>(ℝ<sup>2</sup>). With the decay at infinity W ∈ 𝒮(ℝ<sup>2</sup>).

### 4.4 Identities

For R as in 4.3 let $`P_k=\int_{ℝ}R^2e^{ks}ds`$ and $`T_k=\int_{ℝ}R_s^2e^{ks}ds`$. By 4.3 (with ⅓ < γ < √μ) these integrals converge for k ≥ −⅔, and all boundary terms below vanish. We have

```math
P_0=H(R),\quad T_0=D(R),\quad P_2=N(R),\qquad\text{so by (4.3)}\qquad T_0+\mu P_0=P_2.\qquad(4.6)
```

**Lemma 4.2.** $`P_{4/3}=(2\mu-\frac29)\,P_{-2/3}`$.

*Proof.* Let k = −⅔, $`A=\int R^4e^{(k+2)s}ds`$. Multiply (4.5) by R<sub>s</sub> e<sup>ks</sup> and by ⅓R e<sup>ks</sup> and integrate. The first multiplication gives

```math
-\tfrac k2T_k=-\tfrac k2\mu P_k-\tfrac{k+2}2P_{k+2}+\tfrac{k+2}4A,\quad\text{i.e.}\quad \tfrac13T_k=\tfrac\mu3P_k-\tfrac23P_{k+2}+\tfrac13A,
```

and the second one, since $`\int RR_{ss}e^{ks}=-T_k+\frac{k^2}2P_k`$,

```math
\tfrac13\big(-T_k+\tfrac29P_k\big)=\tfrac13\big(\mu P_k+P_{k+2}-A\big).
```

Add the two equations: $`\frac2{27}P_k=\frac{2\mu}3P_k-\frac13P_{k+2}`$. ∎

### 4.5 The key inequality

**Lemma 4.3.** *Let μ ≥ 1 and let R be as in Lemma 4.1. Then D(R) > μH(R).*

(The radial part of the kinetic energy is larger than the angular part.)

*Proof.* Suppose T<sub>0</sub> ≤ μP<sub>0</sub>. Then P<sub>2</sub> ≤ 2μP<sub>0</sub> by (4.6). Let 𝔼 be the expectation with respect to the probability measure $`P_0^{-1}R^2ds`$, and $`Y=e^{2s/3}=r^{2/3}`$; V = 𝔼(Y−𝔼Y)<sup>2</sup>. Then

```math
𝔼Y^3=\frac{P_2}{P_0}\le2\mu,\qquad 𝔼Y^2=\frac{P_{4/3}}{P_0}=\Big(2\mu-\frac29\Big)𝔼Y^{-1}\ \text{ by Lemma 4.2}.
```

*Lower bound for V.* Since Y<sub>s</sub> = ⅔Y, integration by parts and Cauchy–Schwarz give

```math
\tfrac23P_0\,𝔼Y=\int R^2Y_s\,ds=-2\int RR_s(Y-𝔼Y)ds\le2T_0^{1/2}(P_0V)^{1/2}\le2\sqrt\mu\,P_0V^{1/2},
```

so V ≥ (𝔼Y)<sup>2</sup>/(9μ).

*Upper bound for V.* Let Y′ be an independent copy of Y. As t+1+t<sup>−1</sup> ≥ 3 for t > 0,

```math
3V\le\tfrac12𝔼\Big[(Y-Y')^2\Big(\frac Y{Y'}+1+\frac{Y'}Y\Big)\Big]=\tfrac12𝔼\Big[\frac{Y^3}{Y'}+\frac{Y'^3}Y-Y^2-Y'^2\Big]=𝔼Y^3\,𝔼Y^{-1}-𝔼Y^2
```
```math
\le\Big(2\mu-2\mu+\frac29\Big)𝔼Y^{-1}=\frac{2/9}{2\mu-2/9}\,𝔼Y^2=\frac{V+(𝔼Y)^2}{9\mu-1}.
```

So $`(27\mu-4)V\le(𝔼Y)^2`$. With the lower bound, 27μ−4 ≤ 9μ, i.e. μ ≤ 2/9: a contradiction. ∎

### 4.6 G is strictly decreasing on [1,∞)

Λ is an infimum of affine functions of μ and finite, so it is concave and continuous on (0,∞). Let μ ≥ 1, and let R be a minimiser for μ as above; write D, H, N, F for its integrals. For μ′ > μ

```math
G(\mu')\le\frac NF\cdot\frac{D+\mu'H}{\sqrt{\mu'}}=:g(\mu'),\qquad g'(\mu')=\frac NF\cdot\frac{\mu'H-D}{2\mu'^{3/2}}<0\ \text{ for }\ \mu'<\frac DH .
```

By Lemma 4.3, D/H > μ. So $`G(\mu')\le g(\mu')<g(\mu)=G(\mu)`$ for μ < μ′ ≤ D/H. Now let 1 ≤ μ<sub>1</sub> < μ<sub>2</sub> and let ν be a point where the continuous function G attains its minimum over [μ<sub>1</sub>,μ<sub>2</sub>]. By what we have shown ν < μ<sub>2</sub> is impossible. So ν = μ<sub>2</sub> is the only minimum point and G(μ<sub>2</sub>) < G(μ<sub>1</sub>).

### 4.7 lim inf<sub>μ→∞</sub> G(μ) ≥ 2√3

*The sharp inequality on the line.* For real g ∈ H<sup>1</sup>(ℝ):

```math
\Big(\int(g'^2+g^2)\Big)\int g^2\ \ge\ 2\sqrt3\int g^4.\qquad(4.7)
```

Let B = ∫g<sup>2</sup>, $`\Gamma(y)=\int_{-\infty}^yg^2`$, c > 0. Then

```math
0\le\int\big(g'+c(\Gamma-\tfrac B2)g\big)^2=\int g'^2+c\int(\Gamma-\tfrac B2)(g^2)'+c^2\int(\Gamma-\tfrac B2)^2\Gamma'=\int g'^2-c\int g^4+\frac{c^2B^3}{12}.
```

So $`\int g^4\le c^{-1}\int g'^2+cB^3/12`$; the best c gives $`\int g^4\le3^{-1/2}\|g'\|\|g\|^3`$, and $`\|g'\|^2+\|g\|^2\ge2\|g'\|\|g\|`$ gives (4.7).

*New variables.* Put $`y=\sqrt\mu\log r`$, ϵ = 2/√μ, so r<sup>2</sup> = e<sup>ϵy</sup>. For f ∈ 𝒳, as a function of y,

```math
D+\mu H=\sqrt\mu\,A(f),\quad N=\mu^{-1/2}N_\epsilon(f),\quad F=\mu^{-1/2}F_\epsilon(f),
```
```math
A(f)=\int_{ℝ}(f_y^2+f^2)dy,\quad N_\epsilon(f)=\int_{ℝ}f^2e^{\epsilon y}dy,\quad F_\epsilon(f)=\int_{ℝ}f^4e^{\epsilon y}dy.
```

Hence

```math
G(\mu)=I(\epsilon):=\inf_{0\ne f\in𝒳}\frac{A(f)N_\epsilon(f)}{F_\epsilon(f)},\qquad\epsilon=\frac2{\sqrt\mu}.\qquad(4.8)
```

*Localisation.* Let f ∈ 𝒳 and ℓ > 1. For σ ∈ [0,ℓ<sup>2</sup>) let z<sub>j</sub> = σ+jℓ<sup>2</sup>, j ∈ ℤ, let $`\psi(t)=\frac\pi2(t+\frac12)`$ for |t| ≤ ½, ψ = 0 for t < −½, ψ = π/2 for t > ½, and

```math
\chi_j(y)=\sin\psi\Big(\frac{y-z_j}\ell\Big)\cos\psi\Big(\frac{y-z_{j+1}}\ell\Big).
```

Then $`\sum_j\chi_j^2=1`$, $`\sum_j\chi_j'^2\le\frac{\pi^2}{4\ell^2}\le\frac3{\ell^2}`$, χ<sub>j</sub> is supported in an interval J<sub>j</sub> of length ℓ<sup>2</sup>+ℓ ≤ 2ℓ<sup>2</sup>, and $`\sum_j\chi_j^4=1`$ outside $`𝒯_\sigma=\bigcup_j[z_j-\frac\ell2,z_j+\frac\ell2]`$. Put f<sub>j</sub> = χ<sub>j</sub> f. Since $`\sum\chi_j\chi_j'=0`$,

```math
\sum_jA(f_j)=A(f)+\int\sum_j\chi_j'^2f^2\le\Big(1+\frac3{\ell^2}\Big)A(f),\qquad\sum_jN_\epsilon(f_j)=N_\epsilon(f).
```

Every y belongs to 𝒯<sub>σ</sub> for a fraction 1/ℓ of all σ ∈ [0,ℓ<sup>2</sup>). So we can choose σ with $`\int_{𝒯_\sigma}f^4e^{\epsilon y}dy\le\ell^{-1}F_\epsilon(f)`$, and then $`\sum_jF_\epsilon(f_j)\ge(1-\frac1\ell)F_\epsilon(f)`$. On J<sub>j</sub> the weight e<sup>ϵy</sup> lies between $`e_j:=\min_{J_j}e^{\epsilon y}`$ and $`e^{2\epsilon\ell^2}e_j`$. By (4.7)

```math
F_\epsilon(f_j)\le e^{2\epsilon\ell^2}e_j\int f_j^4\le\frac{e^{2\epsilon\ell^2}}{2\sqrt3}A(f_j)\,e_j\!\int f_j^2\le\frac{e^{2\epsilon\ell^2}}{2\sqrt3}A(f_j)N_\epsilon(f_j).
```

Sum over j and use $`\sum_jA(f_j)N_\epsilon(f_j)\le\sum_jA(f_j)\sum_jN_\epsilon(f_j)`$:

```math
I(\epsilon)\ \ge\ 2\sqrt3\,\Big(1-\frac1\ell\Big)\Big(1+\frac3{\ell^2}\Big)^{-1}e^{-2\epsilon\ell^2}\qquad\text{for all }\ell>1.
```

With ℓ = ϵ<sup>−1/4</sup> and ϵ → 0 we get $`\liminf_{\epsilon\to0}I(\epsilon)\ge2\sqrt3`$.

### 4.8 Upper bound

Take f(y) = sech(√3 y) in (4.8), 0 < ϵ ≤ 2. f ∈ 𝒳, because ϵ < 2√3. $`\int f^2dy=\int f_y^2dy=\frac2{\sqrt3}`$, so A(f) = 4/√3. Integrating $`(\mathrm{sech}^2\,x)''=4\,\mathrm{sech}^2\,x-6\,\mathrm{sech}^4\,x`$ against e<sup>αx</sup>, |α| < 2, gives $`\int\mathrm{sech}^4\,x\,e^{\alpha x}dx=\frac{4-\alpha^2}6\int\mathrm{sech}^2\,x\,e^{\alpha x}dx`$. With α = ϵ/√3,

```math
I(\epsilon)\le\frac4{\sqrt3}\cdot\frac6{4-\epsilon^2/3}=\frac{2\sqrt3}{1-\epsilon^2/12}.
```

For μ = m<sup>2</sup>: $`\epsilon^2/12=\frac1{3m^2}`$.

### 4.9 End of the proof

By 4.6 and 4.7, $`G(\mu)>G(\mu+1)\ge\lim_{\mu'\to\infty}G(\mu')\ge2\sqrt3`$ for all μ ≥ 1. By 4.8, $`G(m^2)\le2\sqrt3\,(1-\frac1{3m^2})^{-1}`$. Insert both in (4.4). ∎

**Remark 4.4.** The leading term is the picture described in the literature (Fibich–Gavish [FG], formally): the vortex is a thin ring of radius ≈ √2 m which carries the one-dimensional soliton with frequency $`1+\frac{m^2}{2m^2}=\frac32`$. $`M_{m+1}-M_m\to8\sqrt3\,\pi=43.5311\ldots`$; so the constant proposed in the task is correct, and $`8\sqrt3\,\pi/\|Q\|^2=3.72032\ldots`$ by Theorem 3.

**Remark 4.5.** M<sub>m</sub> is the smallest mass of all bound states e<sup>imθ</sup> R(r) with real R: for such R the identities $`D+m^2H=N=\frac12F`$ hold (test (BS) with W̅ and use the Pohozaev identity), so $`\Lambda(m^2)\le(D+m^2H)N/F=\frac12N`$. We do not use this.

---

## 5. Proof of Theorem 1 (every d ≥ 2)

Throughout d ≥ 2, p = 1+4/d, n = d−1, m ∈ ℕ, ε = 1/m. Points of ℝ<sup>n</sup> are x = (x<sub>1</sub>,z), x<sub>1</sub> ∈ ℝ, z ∈ ℝ<sup>d−2</sup> (no z if d = 2). A function is called *symmetric* if it is real and depends on z only through |z| (no condition on z if d = 2). C, c > 0 are constants which depend only on d and may change from line to line; all O(·) are uniform in τ ∈ [1,2] and in m ≥ m<sub>1</sub>, where m<sub>1</sub> depends only on d and may be increased.

The idea: W<sub>m</sub> is concentrated near the circle ρ = τm, z = 0, where it looks like a ground state in the d−1 variables (ρ−τm,z) with frequency 1+τ<sup>−2</sup>. The reduced energy $`\tau(1+\tau^{-2})^{3/2}`$ has its minimum at τ = √2.

### 5.1 Ground states on ℝ<sup>n</sup>

We use the following known facts. Note $`1<p<1+\frac4{n-2}`$ (p < ∞ if n ≤ 2).

(G1) −ΔU+U = U<sup>p</sup> has a unique positive radial solution $`U_1\in H^1(ℝ^n)`$; it is smooth, and it decays exponentially together with its derivatives up to order three. ([CGNT], Section 1, for existence, uniqueness, smoothness, monotonicity and exponential decay; the decay of the derivatives follows from elliptic estimates.) For ω > 0, $`U_\omega(x)=\omega^{d/4}U_1(\sqrt\omega x)`$ solves −ΔU+ωU = U<sup>p</sup>.

(G2) (nondegeneracy) The kernel of $`L_\omega=-\Delta+\omega-pU_\omega^{p-1}`$ in H<sup>1</sup>(ℝ<sup>n</sup>) is spanned by $`\partial_1U_\omega,\dots,\partial_nU_\omega`$ ([CGNT], Lemma 2.1, for all n ≥ 1 and all $`p\in(1,1+\frac4{n-2})`$; the general case goes back to Kwong and Weinstein, see there). So a *symmetric* v ∈ H<sup>1</sup>(ℝ<sup>n</sup>) with L<sub>ω</sub> v = 0 is a multiple of ∂<sub>1</sub>U<sub>ω</sub>.

(G3) Let $`A=\int|\nabla U_\omega|^2`$, B = ∫U<sub>ω</sub><sup>2</sup>, $`P=\int U_\omega^{p+1}`$. From A+ωB = P and the Pohozaev identity $`\frac{n-2}2A+\frac n2\omega B=\frac n{p+1}P`$, with $`p+1=\frac{2(d+2)}d`$, we get $`A=\frac n3\omega B`$, $`P=\frac{d+2}3\omega B`$. Hence

```math
\int(\partial_1U_\omega)^2=\frac\omega3\int U_\omega^2,\qquad S(\omega):=\int\Big[\tfrac12|\nabla U_\omega|^2+\tfrac\omega2U_\omega^2-\tfrac{U_\omega^{p+1}}{p+1}\Big]=\frac\omega3\int U_\omega^2=\frac{b_1}3\,\omega^{3/2},\qquad(5.1)
```

where $`b_1=\int U_1^2`$ and $`\int U_\omega^2=\omega^{1/2}b_1`$.

### 5.2 The functional

Let $`ℍ=(0,\infty)\timesℝ^{d-2}\ni(\rho,z)`$, and let H<sub>m</sub> be the Hilbert space of all symmetric $`f\in H^1_{loc}(ℍ)`$ with

```math
\|f\|_m^2=\frac1m\int_{ℍ}\Big(|\nabla f|^2+\Big(1+\frac{m^2}{\rho^2}\Big)f^2\Big)\rho\,d\rho dz<\infty .
```

Its scalar product is ⟨·,·⟩<sub>m</sub>. On H<sub>m</sub> let

```math
E_m(f)=\tfrac12\|f\|_m^2-\frac1{(p+1)m}\int_{ℍ}|f|^{p+1}\rho\,d\rho dz .
```

**Lemma 5.1.** *(a) For symmetric f: f ∈ H<sub>m</sub> if and only if $`e^{im\theta}f(\rho,z)\in H^1(ℝ^d;ℂ)`$, and $`\|e^{im\theta}f\|_{H^1}^2=2\pi m\|f\|_m^2`$. (b) If 0 ≠ f ∈ H<sub>m</sub> and DE<sub>m</sub>(f) = 0, then W = e<sup>imθ</sup> f is a bound state and*

```math
M(W)=4\pi m\,E_m(f).\qquad(5.2)
```

*Proof.* (a) For ρ > 0, $`|\nabla(e^{im\theta}f)|^2=|\nabla f|^2+m^2f^2/\rho^2`$. This gives the formula for the norms on ℝ<sup>d</sup>∖{ρ = 0}. If f ∈ H<sub>m</sub>, then W = e<sup>imθ</sup> f has weak derivatives in L<sup>2</sup> on the whole of ℝ<sup>d</sup>: take cut-offs η<sub>δ</sub> = η(ρ/δ) vanishing near ρ = 0 with η<sub>δ</sub> = 1 for ρ ≥ δ; for $`\varphi\in C_c^\infty(ℝ^d)`$, $`\int|W\varphi\nabla\eta_\delta|\le C\int_{\rho<\delta}\frac{|W|}\rho|\varphi|\to0`$, because W/ρ ∈ L<sup>2</sup>.

(b) Let $`ℰ(W)=\int\frac12|\nabla W|^2+\frac12|W|^2-\frac1{p+1}|W|^{p+1}`$ on the real Hilbert space H<sup>1</sup>(ℝ<sup>d</sup>; ℂ); $`ℰ(e^{im\theta}f)=2\pi mE_m(f)`$. Consider the maps $`\Phi\mapsto e^{-im\alpha}\Phi(\rho e^{i(\theta+\alpha)},z)`$, $`\Phi\mapsto\Phi(\rho e^{i\theta},Oz)`$ with O ∈ O(d−2), and $`\Phi\mapsto\overline{\Phi(\rho e^{-i\theta},z)}`$. They generate a compact group 𝒢 of real-linear isometries which leave ℰ invariant, and the space of fixed points of 𝒢 is $`\{e^{im\theta}g:g\in H_m\}`$. W is a fixed point. So for every Φ ∈ H<sup>1</sup>(ℝ<sup>d</sup>; ℂ) and every g ∈ 𝒢, $`Dℰ(W)\Phi=Dℰ(W)g\Phi`$. Averaging over 𝒢 gives $`Dℰ(W)\Phi=Dℰ(W)\bar\Phi`$ with a fixed point Φ̄, and this is 0 because DE<sub>m</sub>(f) = 0. So W solves (BS).

By [Caz], Theorem 8.1.1, W ∈ W<sup>3,q</sup> for 2 ≤ q < ∞ and W, ∇W decay exponentially. So we may multiply (BS) by W̅ and by x·∇W̅: $`\int|\nabla W|^2+\int|W|^2=\int|W|^{p+1}`$, $`\frac{d-2}2\int|\nabla W|^2+\frac d2\int|W|^2=\frac d{p+1}\int|W|^{p+1}`$. Hence $`\int|\nabla W|^2=\frac{d(p-1)}{2(p+1)}\int|W|^{p+1}=\frac2{p+1}\int|W|^{p+1}`$ and ℰ(W) = ½M(W). ∎

### 5.3 A Sobolev inequality which is uniform in m

**Lemma 5.2.** *There is C<sub>0</sub> = C<sub>0</sub>(d) such that for all m ≥ 1 and f ∈ H<sub>m</sub>*

```math
\frac1m\int_{ℍ}|f|^{p+1}\rho\,d\rho dz\le C_0\|f\|_m^{p+1}.\qquad(5.3)
```

*Proof.* For k = 0, 1, 2, … let $`S_k=(k,k+1)\timesℝ^{d-2}`$ and let A<sub>k</sub> be the part of ‖f‖<sub>m</sub><sup>2</sup> which comes from S<sub>k</sub>, so $`\sum A_k=\|f\|_m^2`$.

*k ≥ 1.* Put X = k/m. On S<sub>k</sub> we have k ≤ ρ ≤ 2k, so

```math
\int_{S_k}(|\nabla f|^2+f^2)d\rho dz\le\frac mkA_k=\frac{A_k}X,\qquad \int_{S_k}f^2d\rho dz\le\frac{2A_k}{X+X^{-1}}\le2\min(X,X^{-1})A_k;
```

for the second estimate note $`\frac1m(1+\frac{m^2}{\rho^2})\rho=\frac\rho m+\frac m\rho\ge X+\frac1{2X}\ge\frac12(X+X^{-1})`$. The Gagliardo–Nirenberg inequality on the slab (0,1)×ℝ<sup>n−1</sup> (dimension n = d−1) is

```math
\int|g|^{p+1}\le C\Big(\int|\nabla g|^2+g^2\Big)^{\frac{d-1}d}\Big(\int g^2\Big)^{\frac3d} .
```

(The exponents are $`\frac{n(p-1)}4=\frac{d-1}d`$ and $`\frac{p+1}2-\frac{d-1}d=\frac3d`$.) As ρ/m ≤ 2X on S<sub>k</sub>,

```math
\frac1m\int_{S_k}|f|^{p+1}\rho\,d\rho dz\le CX\cdot X^{-\frac{d-1}d}\min(X,X^{-1})^{\frac3d}A_k^{\frac{p+1}2}=CX^{\frac1d}\min(X,X^{-1})^{\frac3d}A_k^{\frac{p+1}2}\le CA_k^{\frac{p+1}2}.
```

*k = 0.* Apply the d-dimensional inequality $`\int|\Phi|^{p+1}\le C(\int|\nabla\Phi|^2+\Phi^2)(\int\Phi^2)^{2/d}`$ on $`\{|X|<1\}\timesℝ^{d-2}\subsetℝ^2\timesℝ^{d-2}`$ to $`\Phi(X,z)=f(|X|,z)`$ (this function is in H<sup>1</sup> by the argument of Lemma 5.1(a)). Since $`\int_{S_0}(|\nabla f|^2+f^2)\rho\le mA_0`$ and $`\int_{S_0}f^2\rho\le\int_{S_0}f^2\rho^{-2}\rho\le A_0/m`$, we get $`\frac1m\int_{S_0}|f|^{p+1}\rho\le Cm^{-2/d}A_0^{(p+1)/2}`$.

Sum over k and use $`\sum A_k^{(p+1)/2}\le(\sum A_k)^{(p+1)/2}`$. ∎

*Consequences.* By (5.3) and Hölder's inequality E<sub>m</sub> ∈ C<sup>2</sup>(H<sub>m</sub>), and for f<sub>1</sub>, f<sub>2</sub> with ‖f<sub>i</sub>‖<sub>m</sub> ≤ K, with $`\sigma=\min(1,p-1)=\min(1,\frac4d)`$,

```math
|D^2E_m(f_1)[g,h]-D^2E_m(f_2)[g,h]|\le C(K)\|f_1-f_2\|_m^\sigma\|g\|_m\|h\|_m .\qquad(5.4)
```

(Use $`\big||a|^{p-1}-|b|^{p-1}\big|\le|a-b|^{p-1}`$ if p ≤ 2, and $`\le(p-1)(|a|+|b|)^{p-2}|a-b|`$ if p > 2.)

### 5.4 Approximate solutions

Let $`\chi\in C_c^\infty((\frac12,3))`$, 0 ≤ χ ≤ 1, χ = 1 on [¾,11/4]. For a function g on ℝ<sup>n</sup> and τ ∈ [1,2] let

```math
(𝒯_\tau g)(\rho,z)=\chi(\rho/m)\,g(\rho-\tau m,z).
```

For ½ ≤ ρ/m ≤ 3 the weights satisfy $`\frac12\le\frac\rho m\le3`$ and $`1\le1+\frac{m^2}{\rho^2}\le5`$. So for f supported in this region ‖f‖<sub>m</sub><sup>2</sup> is equivalent to $`\int(|\nabla f|^2+f^2)d\rho dz`$, uniformly in m; and $`\int_{m/2<\rho<3m}g^2d\rho dz\le C\|g\|_m^2`$ for all g ∈ H<sub>m</sub>. In the variables x = (ρ−τm,z) we have ρ/m = τ+εx<sub>1</sub>, $`m^2/\rho^2=(\tau+\varepsilon x_1)^{-2}`$, and χ(ρ/m) = 1 for |x<sub>1</sub>| ≤ m/4. Put

```math
\omega(\tau)=1+\tau^{-2},\quad U_\tau:=U_{\omega(\tau)},\quad L_\tau:=L_{\omega(\tau)},\quad Z_\tau=𝒯_\tau U_\tau,\quad\zeta_\tau=𝒯_\tau\partial_1U_\tau,\quad h_\tau=-\partial_1U_\tau-2\tau^{-2}x_1U_\tau .
```

**Lemma 5.3.** *Let $`s_0(\tau)=\tau S(\omega(\tau))`$. For g ∈ H<sub>m</sub>, and for symmetric Φ ∈ C<sup>2</sup>(ℝ<sup>n</sup>) with $`|\partial^\alpha\Phi(x)|\le Ke^{-c|x|}`$, |α| ≤ 2,*

```math
E_m(Z_\tau)=s_0(\tau)+\frac{\varepsilon^2}{2\tau^3}\int x_1^2U_\tau^2\,dx+O(\varepsilon^3),\qquad(5.5)
```
```math
DE_m(Z_\tau)g=\varepsilon\int h_\tau(\rho-\tau m,z)\,\chi(\rho/m)\,g\,d\rho dz+O(\varepsilon^2)\|g\|_m,\qquad(5.6)
```
```math
D^2E_m(Z_\tau)[𝒯_\tau\Phi,g]=\tau\int(L_\tau\Phi)(\rho-\tau m,z)\,\chi(\rho/m)\,g\,d\rho dz+O(\varepsilon)\|g\|_m\qquad(5.7)
```

*(in (5.7) the constant depends on K, c). In particular, since $`L_\tau\partial_1U_\tau=0`$,*

```math
D^2E_m(Z_\tau)[\zeta_\tau,g]=O(\varepsilon)\|g\|_m.\qquad(5.8)
```

*Proof.* The functions U<sub>τ</sub>, their derivatives and Φ decay exponentially, uniformly in τ ∈ [1,2]. So the region |x<sub>1</sub>| > m/4, where χ may differ from 1, contributes only O(e<sup>−cm</sup>) (times ‖g‖<sub>m</sub>). For |x<sub>1</sub>| ≤ m/4, |εx<sub>1</sub>| ≤ ¼.

(5.5): $`(\tau+\varepsilon x_1)\big(1+(\tau+\varepsilon x_1)^{-2}\big)=\tau+\frac1\tau+\varepsilon x_1(1-\tau^{-2})+\varepsilon^2x_1^2\tau^{-3}+O(\varepsilon^3|x_1|^3)`$, and $`\tau+\frac1\tau=\tau\omega(\tau)`$. So the integrand of E<sub>m</sub>(Z<sub>τ</sub>) is

```math
(\tau+\varepsilon x_1)\Big[\tfrac12|\nabla U_\tau|^2-\tfrac{U_\tau^{p+1}}{p+1}\Big]+\tfrac12U_\tau^2\Big[\tau\omega(\tau)+\varepsilon x_1(1-\tau^{-2})+\tfrac{\varepsilon^2x_1^2}{\tau^3}+O(\varepsilon^3|x_1|^3)\Big];
```

the terms which are odd in x<sub>1</sub> integrate to 0.

(5.6): integrating by parts, $`DE_m(Z_\tau)g=\int[-\Delta Z_\tau-\frac1\rho\partial_\rho Z_\tau+(1+\frac{m^2}{\rho^2})Z_\tau-Z_\tau^p]\,g\,\frac\rho m\,d\rho dz`$. Where χ = 1 the bracket is $`-\frac1\rho\partial_1U_\tau+(\frac{m^2}{\rho^2}-\tau^{-2})U_\tau`$. Multiplied by $`\frac\rho m=\tau+\varepsilon x_1`$ it is

```math
-\varepsilon\partial_1U_\tau+\big[(\tau+\varepsilon x_1)^{-1}-\tau^{-2}(\tau+\varepsilon x_1)\big]U_\tau=\varepsilon h_\tau+O(\varepsilon^2x_1^2U_\tau).
```

(5.7): in the same way, where χ = 1 the factor of g is $`(\tau+\varepsilon x_1)(-\Delta\Phi+\Phi-pU_\tau^{p-1}\Phi)+(\tau+\varepsilon x_1)^{-1}\Phi-\varepsilon\partial_1\Phi=\tau L_\tau\Phi+O\big(\varepsilon(1+|x_1|)(|\Delta\Phi|+|\nabla\Phi|+|\Phi|)\big)`$. ∎

*The function s<sub>0</sub>.* By (5.1),

```math
s_0(\tau)=\frac{b_1}3\,\tau\,(1+\tau^{-2})^{3/2}=\frac{b_1}3\big(\tau^{2/3}+\tau^{-4/3}\big)^{3/2}.
```

$`\tau^{2/3}+\tau^{-4/3}`$ is strictly decreasing for τ < √2 and strictly increasing for τ > √2. So on [1,2] s<sub>0</sub> has a unique minimum point, τ = √2, in the interior. There ω = 3/2, and with U = U<sub>3/2</sub> and b = ∫U<sup>2</sup>

```math
s_0(\sqrt2)=\sqrt2\,S(\tfrac32)=\frac b{\sqrt2}.\qquad(5.9)
```

### 5.5 Uniform invertibility

Let $`\zeta_\tau^\perp=\{f\in H_m:\langle f,\zeta_\tau\rangle_m=0\}`$, let Π<sub>τ</sub> be the orthogonal projection of H<sub>m</sub> onto ζ<sub>τ</sub><sup>⊥</sup>, and let $`ℒ_\tau:H_m\to H_m`$ be the self-adjoint operator with $`\langleℒ_\tau f,g\rangle_m=D^2E_m(Z_\tau)[f,g]`$. We have c ≤ ‖ζ<sub>τ</sub>‖<sub>m</sub> ≤ C, since $`\|\zeta_\tau\|_m^2=\tau\int(|\nabla\partial_1U_\tau|^2+\omega(\tau)(\partial_1U_\tau)^2)+O(\varepsilon)`$.

**Lemma 5.4.** *There are m<sub>1</sub> and κ > 0 such that for m ≥ m<sub>1</sub>, τ ∈ [1,2] the operator $`𝒜_\tau=\Pi_\tauℒ_\tau|_{\zeta_\tau^\perp}`$ is an isomorphism of ζ<sub>τ</sub><sup>⊥</sup> and $`\|𝒜_\tau^{-1}\|\le1/\kappa`$.*

*Proof.* 𝒜<sub>τ</sub> is self-adjoint, so it is enough to show $`\|𝒜_\tau f\|_m\ge\kappa\|f\|_m`$ on ζ<sub>τ</sub><sup>⊥</sup>. If this is false, there are m<sub>j</sub> → ∞, $`\tau_j\to\tau_*\in[1,2]`$, $`f_j\in\zeta_{\tau_j}^\perp\subset H_{m_j}`$ with $`\|f_j\|_{m_j}=1`$ and $`\|𝒜_{\tau_j}f_j\|_{m_j}\to0`$. For every g ∈ H<sub>m<sub>j</sub></sub> we write $`g=\Pi g+\beta\zeta_{\tau_j}`$ with |β| ≤ C‖g‖ and use (5.8):

```math
\big|D^2E_{m_j}(Z_{\tau_j})[f_j,g]\big|\le o(1)\,\|g\|_{m_j}\qquad\text{uniformly in }g\in H_{m_j}.\qquad(5.10)
```

Let $`v_j(x)=f_j(\tau_jm_j+x_1,z)`$ for |x<sub>1</sub>| ≤ m<sub>j</sub>/4. These functions are bounded in $`H^1(\{|x_1|\le m_j/4\})`$. For a subsequence v<sub>j</sub> → v weakly in $`H^1_{loc}(ℝ^n)`$ and strongly in $`L^2_{loc}(ℝ^n)`$, where v ∈ H<sup>1</sup>(ℝ<sup>n</sup>) is symmetric. For a symmetric $`\varphi\in C_c^\infty(ℝ^n)`$ take $`g(\rho,z)=\varphi(\rho-\tau_jm_j,z)`$ in (5.10). On the support of g, ρ/m<sub>j</sub> → τ<sub>\*</sub> and $`Z_{\tau_j}\to U_{\tau_*}`$ uniformly, so in the limit

```math
\tau_*\int\big[\nabla v\cdot\nabla\varphi+\omega(\tau_*)v\varphi-pU_{\tau_*}^{p-1}v\varphi\big]dx=0 .
```

As v is symmetric, this holds for all φ ∈ C<sub>c</sub><sup>∞</sup>. So $`L_{\tau_*}v=0`$, and by (G2) $`v=\beta\,\partial_1U_{\tau_*}`$. Because the ζ<sub>τ<sub>j</sub></sub> are exponentially localised, uniformly in j, we may pass to the limit in $`0=\langle f_j,\zeta_{\tau_j}\rangle_{m_j}`$ and get $`0=\tau_*\beta\int(|\nabla\partial_1U_{\tau_*}|^2+\omega(\tau_*)(\partial_1U_{\tau_*})^2)`$, so β = 0, v = 0.

Now take g = f<sub>j</sub> in (5.10): $`1=\|f_j\|_{m_j}^2=\frac p{m_j}\int Z_{\tau_j}^{p-1}f_j^2\rho\,d\rho dz+o(1)\le C\int_{|x_1|\le m_j/4}U_{\tau_j}^{p-1}v_j^2dx+o(1)`$. $`U_{\tau_j}^{p-1}`$ is small outside a large ball, uniformly in j; v<sub>j</sub> is bounded in L<sup>2</sup> and v<sub>j</sub> → 0 in L<sup>2</sup><sub>loc</sub>. So the right side tends to 0, a contradiction. ∎

### 5.6 Reduction to one parameter, and a critical point

In the rest of the proof ‖·‖= ‖·‖<sub>m</sub> and ∇E<sub>m</sub> is the gradient with respect to ⟨·,·⟩<sub>m</sub>.

**Lemma 5.5.** *There are r<sub>0</sub> > 0, C<sub>2</sub> and m<sub>1</sub> such that for m ≥ m<sub>1</sub>, τ ∈ [1,2] there is exactly one φ<sub>τ</sub> ∈ ζ<sub>τ</sub><sup>⊥</sup> with ‖φ<sub>τ</sub>‖ ≤ r<sub>0</sub> and*

```math
\nabla E_m(Z_\tau+\varphi_\tau)=\lambda_\tau\zeta_\tau\qquad\text{for some }\lambda_\tau\inℝ.\qquad(5.11)
```

*Moreover ‖φ<sub>τ</sub>‖ ≤ C<sub>2</sub>ε, and τ ↦ (φ<sub>τ</sub>,λ<sub>τ</sub>) is continuous on [1,2] and C<sup>1</sup> on (1,2).*

*Proof.* Write $`\nabla E_m(Z_\tau+\varphi)=\nabla E_m(Z_\tau)+ℒ_\tau\varphi+𝒩_\tau(\varphi)`$. By (5.4), $`\|𝒩_\tau(\varphi)-𝒩_\tau(\psi)\|\le C(\|\varphi\|+\|\psi\|)^\sigma\|\varphi-\psi\|`$ for ‖φ‖, ‖ψ‖ ≤ 1, and 𝒩<sub>τ</sub>(0) = 0. By (5.6), $`\|\nabla E_m(Z_\tau)\|\le C\varepsilon`$. (5.11) is equivalent to the fixed point equation $`\varphi=-𝒜_\tau^{-1}\Pi_\tau(\nabla E_m(Z_\tau)+𝒩_\tau(\varphi))`$. If r<sub>0</sub> is small and then m is large, the right side is a contraction with constant ½ of the ball $`\{\varphi\in\zeta_\tau^\perp:\|\varphi\|\le r_0\}`$ into itself; its fixed point satisfies $`\|\varphi_\tau\|\le2\kappa^{-1}C\varepsilon`$.

For fixed m, τ ↦ Z<sub>τ</sub> and τ ↦ ζ<sub>τ</sub> are C<sup>1</sup> maps into H<sub>m</sub>, because $`Z_\tau(\rho,z)=\chi(\rho/m)U_{\omega(\tau)}(\rho-\tau m,z)`$. So $`ℱ(\tau,\varphi,\lambda)=(\nabla E_m(Z_\tau+\varphi)-\lambda\zeta_\tau,\langle\varphi,\zeta_\tau\rangle_m)`$ is a C<sup>1</sup> map into H<sub>m</sub>×ℝ (defined also for τ in a neighbourhood of [1,2]). Its derivative with respect to (φ,λ) at a zero is $`(\psi,\nu)\mapsto(D^2E_m(Z_\tau+\varphi_\tau)\psi-\nu\zeta_\tau,\langle\psi,\zeta_\tau\rangle_m)`$, with D<sup>2</sup>E<sub>m</sub> read as an operator. If we replace $`D^2E_m(Z_\tau+\varphi_\tau)`$ by ℒ<sub>τ</sub>, this map is invertible with a bound for the inverse which is uniform in m, τ, by Lemma 5.4; the difference is O(ε<sup>σ</sup>) by (5.4). So it is invertible for large m, and the implicit function theorem together with the uniqueness of φ<sub>τ</sub> in the ball gives the regularity. ∎

Let $`s(\tau)=E_m(Z_\tau+\varphi_\tau)`$, 1 ≤ τ ≤ 2. By Taylor's formula and (5.4)

```math
s(\tau)=E_m(Z_\tau)+DE_m(Z_\tau)\varphi_\tau+\tfrac12\langleℒ_\tau\varphi_\tau,\varphi_\tau\rangle_m+O(\varepsilon^{2+\sigma}).
```

The scalar product of (5.11) with φ<sub>τ</sub> gives $`\langleℒ_\tau\varphi_\tau,\varphi_\tau\rangle_m=-DE_m(Z_\tau)\varphi_\tau+O(\varepsilon^{2+\sigma})`$. So

```math
s(\tau)=E_m(Z_\tau)+\tfrac12DE_m(Z_\tau)\varphi_\tau+O(\varepsilon^{2+\sigma})=s_0(\tau)+O(\varepsilon^2).\qquad(5.12)
```

**Lemma 5.6.** *For m ≥ m<sub>1</sub> let τ<sub>m</sub> be a minimum point of s on [1,2]. Then τ<sub>m</sub> → √2 as m → ∞, and for large m the function $`R_m:=Z_{\tau_m}+\varphi_{\tau_m}`$ satisfies DE<sub>m</sub>(R<sub>m</sub>) = 0.*

*Proof.* By (5.12) s → s<sub>0</sub> uniformly on [1,2], and √2 is the unique minimum point of s<sub>0</sub> on [1,2]. So τ<sub>m</sub> → √2, and for large m τ<sub>m</sub> ∈ (1,2), s′(τ<sub>m</sub>) = 0. By (5.11) and by differentiating $`\langle\zeta_\tau,\varphi_\tau\rangle_m=0`$,

```math
s'(\tau)=\lambda_\tau\langle\zeta_\tau,\partial_\tau Z_\tau+\partial_\tau\varphi_\tau\rangle_m=\lambda_\tau\big(\langle\zeta_\tau,\partial_\tau Z_\tau\rangle_m-\langle\partial_\tau\zeta_\tau,\varphi_\tau\rangle_m\big).
```

Here $`\partial_\tau Z_\tau=-m\zeta_\tau+𝒯_\tau(\partial_\tau U_\tau)`$ and $`\partial_\tau\zeta_\tau=-m𝒯_\tau(\partial_1^2U_\tau)+𝒯_\tau(\partial_\tau\partial_1U_\tau)`$. So the bracket is $`-m\|\zeta_\tau\|^2+O(1)+O(m)O(\varepsilon)=-m\|\zeta_\tau\|^2+O(1)`$, which is not 0 for large m. Hence λ<sub>τ<sub>m</sub></sub> = 0. ∎

### 5.7 The energy up to order ε<sup>2</sup>

Let ω = 3/2, U = U<sub>3/2</sub>, $`L=L_{3/2}=-\Delta+\frac32-pU^{p-1}`$, $`h=h_{\sqrt2}=-\partial_1U-x_1U`$.

**Lemma 5.7.** $`\Psi:=\frac{x_1}6\big(dU+x\cdot\nabla U\big)`$ *satisfies LΨ = h.*

*Proof.* We keep ω general for a moment. LU = −(p−1)U<sup>p</sup>. Since $`\Delta(x\cdot\nabla U)=x\cdot\nabla\Delta U+2\Delta U`$ and $`x\cdot\nabla(-\Delta U+\omega U-U^p)=0`$, $`L(x\cdot\nabla U)=-2\Delta U=2U^p-2\omega U`$. So $`V=\frac16(dU+x\cdot\nabla U)`$ satisfies, with d(p−1) = 4, $`LV=\frac16(-4U^p+2U^p-2\omega U)=-\frac13(U^p+\omega U)`$. For radial U, with r = |x|: $`\partial_1(x\cdot\nabla U)=\frac{x_1}r(rU')'=\frac{x_1}r(U'+rU'')`$ and $`rU''=r(\omega U-U^p)-(n-1)U'`$, so $`\partial_1(x\cdot\nabla U)=(2-n)\partial_1U+x_1(\omega U-U^p)`$, and $`\partial_1V=\frac16\big[(d+2-n)\partial_1U+x_1(\omega U-U^p)\big]=\frac12\partial_1U+\frac16x_1(\omega U-U^p)`$ because n = d−1. Hence

```math
L(x_1V)=x_1LV-2\partial_1V=-\tfrac13x_1(U^p+\omega U)-\partial_1U-\tfrac13x_1(\omega U-U^p)=-\partial_1U-\tfrac{2\omega}3x_1U.
```

For ω = 3/2 this is h. ∎

**Lemma 5.8.** *Let τ = τ<sub>m</sub> or τ = √2. Then*

```math
s(\tau)=s_0(\tau)+\frac{\varepsilon^2}{\sqrt2}\,\Sigma+o(\varepsilon^2),\qquad\Sigma=\frac14\int x_1^2U^2dx-\frac12\int h\Psi\,dx.\qquad(5.13)
```

*Proof.* In both cases τ → √2 as m → ∞. So U<sub>τ</sub> → U, h<sub>τ</sub> → h, L<sub>τ</sub> Ψ → LΨ = h in L<sup>2</sup>(ℝ<sup>n</sup>). By (5.6) and (5.7), for g ∈ H<sub>m</sub>,

```math
DE_m(Z_\tau)g=\varepsilon\int h\chi g+o(\varepsilon)\|g\|,\qquad D^2E_m(Z_\tau)[𝒯_\tau\Psi,g]=\tau\int h\chi g+o(1)\|g\|
```

(h taken at (ρ−τm,z)). Put $`\varphi^*=-\frac\varepsilon\tau𝒯_\tau\Psi`$. Then ‖φ<sup>\*</sup>‖ = O(ε) and $`\|ℒ_\tau\varphi^*+\nabla E_m(Z_\tau)\|=o(\varepsilon)`$. Write $`\varphi^*=\Pi_\tau\varphi^*+\beta\zeta_\tau`$, β = O(ε). By (5.8), $`\|ℒ_\tau\beta\zeta_\tau\|=O(\varepsilon^2)`$. By (5.11), $`𝒜_\tau\varphi_\tau=-\Pi_\tau\nabla E_m(Z_\tau)+O(\varepsilon^{1+\sigma})`$. So $`𝒜_\tau(\varphi_\tau-\Pi_\tau\varphi^*)=o(\varepsilon)`$, and Lemma 5.4 gives

```math
\varphi_\tau=\varphi^*-\beta\zeta_\tau+o(\varepsilon)\ \text{ in }H_m.
```

Next, $`DE_m(Z_\tau)\zeta_\tau=\varepsilon\int h\,\partial_1U\,dx+o(\varepsilon)=o(\varepsilon)`$, since $`\int h\,\partial_1U=\int(L\Psi)\partial_1U=\int\Psi\,L\partial_1U=0`$. Therefore

```math
DE_m(Z_\tau)\varphi_\tau=DE_m(Z_\tau)\varphi^*+o(\varepsilon^2)=-\frac{\varepsilon^2}{\sqrt2}\int h\Psi\,dx+o(\varepsilon^2).
```

Insert this and (5.5) (with $`\frac1{2\tau^3}\to\frac1{4\sqrt2}`$) in (5.12). ∎

*Conclusion of this step.* By minimality $`s(\tau_m)\le s(\sqrt2)=s_0(\sqrt2)+\frac{\varepsilon^2}{\sqrt2}\Sigma+o(\varepsilon^2)`$. On the other hand $`s(\tau_m)=s_0(\tau_m)+\frac{\varepsilon^2}{\sqrt2}\Sigma+o(\varepsilon^2)\ge s_0(\sqrt2)+\frac{\varepsilon^2}{\sqrt2}\Sigma+o(\varepsilon^2)`$. With (5.9),

```math
E_m(R_m)=s(\tau_m)=\frac1{\sqrt2}\Big(b+\frac\Sigma{m^2}\Big)+o\Big(\frac1{m^2}\Big).\qquad(5.14)
```

### 5.8 Σ ≥ b/12 > 0

Let $`a=\int x_1^2U^2`$, b = ∫U<sup>2</sup>, $`e=\frac1n\int|x|^2|\nabla U|^2=\int x_1^2U'(|x|)^2dx`$. The four terms of $`\int h\Psi=\frac16\int(-\partial_1U-x_1U)\,x_1(dU+x\cdot\nabla U)`$ are

```math
-\tfrac d6\int x_1U\partial_1U=\tfrac d{12}b,\qquad-\tfrac16\int x_1\partial_1U\,(x\cdot\nabla U)=-\tfrac e6,\qquad-\tfrac d6\int x_1^2U^2=-\tfrac d6a,
```
```math
-\tfrac16\int x_1^2U\,x\cdot\nabla U=-\tfrac1{12}\int x_1^2\,x\cdot\nabla(U^2)=\tfrac{n+2}{12}a=\tfrac{d+1}{12}a .
```

So $`\int h\Psi=\frac d{12}b-\frac{d-1}{12}a-\frac e6`$ and

```math
\Sigma=\frac{d+5}{24}\,a-\frac d{24}\,b+\frac e{12}.\qquad(5.15)
```

*Two elementary inequalities.* (Heisenberg) $`b=-2\int x_1U\partial_1U\le2a^{1/2}(\int(\partial_1U)^2)^{1/2}`$, and $`\int(\partial_1U)^2=\frac b2`$ by (5.1) with ω = 3/2. So a ≥ b/2. (Hardy) $`nb=-2\int U\,x\cdot\nabla U\le2b^{1/2}(ne)^{1/2}`$, so $`e\ge\frac n4b=\frac{d-1}4b`$. Therefore

```math
\Sigma\ge\Big(\frac{d+5}{48}-\frac{2d}{48}+\frac{d-1}{48}\Big)b=\frac b{12}.
```

### 5.9 Mass asymptotics and positivity

By Lemma 5.6, Lemma 5.1(b) and (5.14), $`W_m=e^{im\theta}R_m`$ is a bound state for large m (R<sub>m</sub> ≠ 0, because ‖Z<sub>τ</sub>‖ ≥ c and ‖φ<sub>τ</sub>‖ ≤ Cε), and

```math
M(W_m)=4\pi mE_m(R_m)=2\sqrt2\,\pi\,b\,m+\frac{2\sqrt2\,\pi\,\Sigma}m+o\Big(\frac1m\Big).
```

So c<sub>d</sub> = 2√2 πb, $`c_d'=2\sqrt2\,\pi\Sigma\ge c_d/12`$.

*Positivity.* Let $`R^-=\max(-R_m,0)\in H_m`$. As Z<sub>τ</sub> ≥ 0, $`0\le R^-\le|\varphi_{\tau_m}|`$. From $`DE_m(R_m)R^-=0`$ we get $`\|R^-\|^2=\frac1m\int(R^-)^{p+1}\rho\,d\rho dz`$. By (5.3) the right side is $`\le C_0\|R^-\|^{p+1}`$, so R<sup>−</sup> = 0 or $`\|R^-\|\ge C_0^{-1/(p-1)}`$. It is also $`\le\frac1m\int|\varphi_{\tau_m}|^{p+1}\rho\le C_0(C_2\varepsilon)^{p+1}\to0`$. So R<sup>−</sup> = 0 for large m. Thus R<sub>m</sub> ≥ 0, R<sub>m</sub> ≠ 0; R<sub>m</sub> is of class C<sup>2</sup> for ρ > 0 (Theorem 8.1.1 of [Caz]) and satisfies $`-\Delta R_m-\frac1\rho\partial_\rho R_m+(1+\frac{m^2}{\rho^2})R_m=R_m^p\ge0`$, so R<sub>m</sub> > 0 for ρ > 0 by the strong maximum principle.

### 5.10 W<sub>m</sub> ∈ 𝒮(ℝ<sup>d</sup>) if 2m/d is an integer

Let κ = 2m/d ∈ ℕ, R = R<sub>m</sub>, W = W<sub>m</sub>. By [Caz], Theorem 8.1.1, W is bounded and $`|W|+|\nabla W|\le Ce^{-c|x|}`$ (here C, c depend on m). Put

```math
v(Y,z)=|Y|^{-m}R(|Y|,z),\qquad(Y,z)\inℝ^{2m+2}\timesℝ^{d-2},\ Y\ne0.
```

*The equation of v.* With R = ρ<sup>m</sup> v we have $`R_{\rho\rho}+\frac1\rho R_\rho-\frac{m^2}{\rho^2}R=\rho^m(v_{\rho\rho}+\frac{2m+1}\rho v_\rho)`$, and $`R^p=\rho^m\rho^{4m/d}v^p`$. So for Y ≠ 0

```math
-\Delta v+v=|Y|^{2\kappa}v^p=𝒱 v,\qquad𝒱:=|Y|^{2\kappa}v^{p-1}=R^{p-1}=|W|^{p-1},\qquad(5.16)
```

where Δ is the Laplacian of $`ℝ^{2m+2}\timesℝ^{d-2}`$, and |Y|<sup>2κ</sup> is a polynomial in Y. v ∈ H<sup>1</sup>: $`\int v^2\rho^{2m+1}=\int R^2\rho`$, and $`|\nabla v|^2\rho^{2m+1}\le2(|\nabla R|^2+m^2R^2/\rho^2)\rho`$. The set {Y = 0} has codimension 2m+2 ≥ 4, so $`v\in H^1(ℝ^{2m+2}\timesℝ^{d-2})`$ and (5.16) holds weakly in the whole space (cut-offs η(|Y|/δ) have $`\|\nabla[\eta(|Y|/\delta)]\|_{L^2(K)}\to0`$ on compact sets K).

*Smoothness.* 𝒱 is bounded, so v is locally bounded, $`v\in W^{2,q}_{loc}`$ for all q < ∞, v ∈ C<sup>1,α</sup>. v ≥ 0, v ≠ 0, so v > 0 everywhere by the strong maximum principle (Harnack inequality). Then v<sup>p</sup> is as smooth as v, and by Schauder estimates and induction $`v\in C^\infty(ℝ^{2m+2}\timesℝ^{d-2})`$. Since v depends on Y only through |Y|,

```math
W(x_1,x_2,z)=(x_1+ix_2)^m\,v\big((x_1,x_2,0,\dots,0),z\big),\qquad(5.17)
```

so W ∈ C<sup>∞</sup>(ℝ<sup>d</sup>).

*Decay.* Let $`\xi_0=(Y_0,z_0)`$ and ṽ = v/v(ξ<sub>0</sub>). By (5.16) with bounded 𝒱 and the Harnack inequality, C<sup>−1</sup> ≤ ṽ ≤ C in the ball B<sub>1</sub>(ξ<sub>0</sub>), with C independent of ξ<sub>0</sub>. There $`-\Delta\tilde v+\tilde v=a(Y)\tilde v^p`$, $`a(Y)=|Y|^{2\kappa}v(\xi_0)^{p-1}`$. All derivatives of a are bounded in B<sub>1</sub>(ξ<sub>0</sub>), uniformly in ξ<sub>0</sub>: if |Y<sub>0</sub>| ≥ 2, then $`|\partial^\alpha|Y|^{2\kappa}|\le C_\alpha|Y|^{2\kappa}`$ and $`|Y|^{2\kappa}v(\xi_0)^{p-1}\le C𝒱(\xi)\le C`$; if |Y<sub>0</sub>| ≤ 2, then $`v(\xi_0)\le C\|v\|_{L^2}`$ by local boundedness for (5.16). Interior elliptic estimates give $`|\partial^\alpha\tilde v(\xi_0)|\le C_\alpha`$, that is |∂<sup>α</sup> v| ≤ C<sub>α</sub> v in the whole space. Finally v decays exponentially: v ≤ R for |Y| ≥ 1, and for |Y| ≤ 1 $`v(Y,z)\le Cv(Y',z)`$ with |Y′| = 1 by Harnack. So all derivatives of v, and by (5.17) all derivatives of W, decay exponentially: W ∈ 𝒮(ℝ<sup>d</sup>). This completes the proof of Theorem 1. ∎

**Remark 5.9.** If 2m/d is not an integer, W<sub>m</sub> still belongs to W<sup>3,q</sup>, 2 ≤ q < ∞, with exponential decay of W<sub>m</sub>, ∇W<sub>m</sub> ([Caz], Theorem 8.1.1), so Proposition 2.1 applies with $`u_W\in C((-\infty,0);\Sigma)`$.

**Remark 5.10.** For d = 2: $`U=\sqrt3\,\mathrm{sech}(\sqrt{3/2}\,x)`$, b = 2√6, $`c_2=2\sqrt2\,\pi\cdot2\sqrt6=8\sqrt3\,\pi`$, in agreement with Theorem 2; (5.15) gives c<sub>2</sub>′ = 5.5378…, which is between c<sub>2</sub>/12 = 3.62… and the bound $`8\sqrt3\,\pi/3=14.51\ldots`$ from Theorem 2.

---

## 6. Theorem 3: explicit examples (computer-assisted)

This section is independent of Sections 4 and 5. The programs, the data and three detailed texts with all lemmas and proofs are in the folder `cert/`: `CERT.md` for part (a), `CERT_VORTEX.md` for part (b), `CERT_d34.md` and `METHOD_d34_second.md` for part (c). For each part there are two programs which use different arithmetic and different error estimates, and each program alone proves the statement. Here is the complete argument for the first program of part (a); after it we describe what is different in parts (b) and (c).

### 6.1 Part (a): radial states, d = 2

For β ∈ ℝ let u<sub>β</sub> be the solution of

```math
u''+\frac{u'}r-u+u^3=0\ (r>0),\qquad u(0)=\beta,\ u'(0)=0,\qquad(6.1)
```

and $`ℋ=\frac12u'^2-\frac12u^2+\frac14u^4`$. Then ℋ′ = −u′<sup>2</sup>/r ≤ 0; since $`ℋ=\frac12u'^2+\frac14(u^2-1)^2-\frac14`$, u<sub>β</sub> exists on [0,∞). u<sub>β</sub>(r), u′<sub>β</sub>(r) are continuous in (β,r). If β ≠ 0, u and u′ have no common zero; so zeros are simple, and ℋ > 0 at a zero.

**Lemma 6.1.** *Let k ≥ 0, 0 < β<sub>−</sub> < β<sub>+</sub>, B = [β<sub>−</sub>,β<sub>+</sub>], $`0<r_1\le r_-,r_+`$. Assume*

*(A) for all β ∈ B: u<sub>β</sub> has exactly k zeros in (0,r<sub>1</sub>], $`0<|u_\beta(r_1)|<1`$, $`u_\beta(r_1)u'_\beta(r_1)<0`$;*

*(B) u<sub>β<sub>−</sub></sub> has exactly k zeros in (0,r<sub>−</sub>] and $`ℋ_{\beta_-}(r_-)<0`$;  (C) u<sub>β<sub>+</sub></sub> has at least k+1 zeros in (0,r<sub>+</sub>].*

*Then for some $`\beta^*\in(\beta_-,\beta_+)`$ the function u = u<sub>β<sup>\*</sup></sub> has exactly k zeros, $`W(x)=u(|x|)\in𝒮(ℝ^2)`$ solves (BS), and with* $`\kappa=(1-\frac12u(r_1)^2)^{1/2}`$

```math
0<\int_{r_1}^\infty u^2r\,dr\le u(r_1)^2\Big(\frac{r_1}{2\kappa}+\frac1{4\kappa^2}\Big).\qquad(6.2)
```

*Proof.* The sign σ of u<sub>β</sub>(r<sub>1</sub>) is constant on B. Let w<sub>β</sub> = σu<sub>β</sub> and $`T(\beta)=\sup\{R>r_1:w_\beta>0,\,w_\beta'<0\text{ on }[r_1,R]\}\in(r_1,\infty]`$. If T = T(β) < ∞, exactly one of w<sub>β</sub>(T), w′<sub>β</sub>(T) is 0. So B is the disjoint union of $`𝒵=\{T<\infty,w_\beta(T)=0>w_\beta'(T)\}`$, $`𝒩=\{T<\infty,w_\beta(T)>0=w_\beta'(T)\}`$, 𝒟 = {T = ∞}.

𝒵 is open in B (for β<sub>0</sub> ∈ 𝒵 and small ϵ > 0: w′<sub>β<sub>0</sub></sub> < 0 on [r<sub>1</sub>,T+ϵ], $`w_{\beta_0}(T+\epsilon)<0`$, and this persists for β near β<sub>0</sub>). 𝒩 is open in B: for β<sub>0</sub> ∈ 𝒩, 0 < w(T) < 1, so $`w''(T)=w(T)-w(T)^3>0`$, hence w > 0 on [r<sub>1</sub>,T+ϵ] and w′(T+ϵ) > 0, which persists. If β ∈ 𝒩, then $`ℋ_\beta(T)=\frac14w(T)^2(w(T)^2-2)<0`$, so u<sub>β</sub> has no zero after r<sub>1</sub>. If β ∈ 𝒟, then $`(rw')'=r(w-w^3)>0`$ on [r<sub>1</sub>,∞), so rw′ increases to a limit c ≤ 0; c < 0 would give w → −∞; so rw′ → 0. w decreases to a limit l ∈ [0,1); l > 0 would give (rw′)′ ≥ μr with μ > 0, impossible. So w, w′ → 0 and ℋ<sub>β</sub> ≥ 0.

By (A), (C) and what we have shown, β<sub>+</sub> ∈ 𝒵. By (A), (B), u<sub>β<sub>−</sub></sub> has no zero after r<sub>1</sub>, and ℋ<sub>β<sub>−</sub></sub> < 0 at r<sub>−</sub>, so β<sub>−</sub> ∈ 𝒩. As B is connected, 𝒟 ≠ ∅; let β<sup>\*</sup> ∈ 𝒟. For u = u<sub>β<sup>\*</sup></sub>, ℋ ≥ 0 gives $`w'^2\ge w^2(1-\frac12w^2)\ge\kappa^2w^2`$ on [r<sub>1</sub>,∞), so $`w(r)\le w(r_1)e^{-\kappa(r-r_1)}`$ and (6.2) follows. $`-rw'=\int_r^\infty s(w-w^3)ds`$ gives the decay of w′, and the equation that of all derivatives. W is smooth at 0, since u is there a convergent power series in r<sup>2</sup> (Lemma 6.2). ∎

**Lemma 6.2 (first step).** *Let a<sub>0</sub> = β, $`a_{j+1}=(a_j-c_j)/(4(j+1)^2)`$, $`b_j=\sum_{i\le j}a_ia_{j-i}`$, $`c_j=\sum_{i\le j}a_ib_{j-i}`$. If C ≥ |β| and $`q\ge\frac14(1+C^2)`$, then |a<sub>j</sub>| ≤ Cq<sup>j</sup>, $`|b_j|\le C^2(j+1)q^j`$, and $`u_\beta(r)=\sum a_jr^{2j}`$ for r < q<sup>−1/2</sup>. If qh<sup>2</sup> < ½, u<sub>β</sub> has no zero in [0,h].*

**Lemma 6.3 (Taylor steps).** *Let ϱ > 0 and let u solve (6.1) near ϱ with u(ϱ) = a<sub>0</sub>, u′(ϱ) = a<sub>1</sub>. Let $`a_{-1}=c_{-1}=0`$, b<sub>j</sub>, c<sub>j</sub> as above, and*

```math
a_{j+2}=\frac{a_j-c_j+(a_{j-1}-c_{j-1})/\varrho-(j+1)^2a_{j+1}/\varrho}{(j+1)(j+2)}\quad(j\ge0).
```

*If |a<sub>0</sub>| ≤ C, |a<sub>1</sub>| ≤ Cq and $`\big(q^{-2}+\varrho^{-1}q^{-3}\big)\frac{1+C^2}2+\frac1{\varrho q}\le1`$, then |a<sub>j</sub>| ≤ Cq<sup>j</sup>, $`|b_j|\le C^2(j+1)q^j`$ for all j and $`u(\varrho+t)=\sum a_jt^j`$ for 0 ≤ t < 1/q.*

*Proof of both.* The recursions are (6.1) for power series (multiply (6.1) by r). The bounds follow by induction from #{i+l = j} = j+1 and $`\#\{i+l+k=j\}=\frac12(j+1)(j+2)`$. In Lemma 6.2: $`|a_{j+1}|\le Cq^j\big[\frac1{4(j+1)^2}+\frac{C^2(j+2)}{8(j+1)}\big]\le Cq^j\frac{1+C^2}4`$. In Lemma 6.3:

```math
|a_{j+2}|\le\frac{Cq^j+Cq^{j-1}/\varrho}{(j+1)(j+2)}+\frac{C^3q^j+C^3q^{j-1}/\varrho}2+\frac{j+1}{j+2}\cdot\frac{Cq^{j+1}}\varrho\le Cq^{j+2}\Big[\Big(\frac1{q^2}+\frac1{\varrho q^3}\Big)\frac{1+C^2}2+\frac1{\varrho q}\Big].
```

The last statement of Lemma 6.2: with C = |β|, $`|u_\beta(r)-\beta|\le|\beta|\sum_{j\ge1}(qh^2)^j<|\beta|`$. ∎

*What is checked.* The remainders of the truncated series for u, u′ and ∫u<sup>2</sup>r dr are bounded by geometric sums. `verify_arb.py` (python-flint/Arb, 400 bits, degree 100) encloses u, u′, $`\int_0^ru^2s\,ds`$ step by step with r<sub>1</sub> = 24, r<sub>±</sub> = 72, counts zeros (certified signs at the ends of a step and u′ ≠ 0 in the step if 0 is in the range of u), and verifies (A) with the whole interval [β<sub>−</sub>,β<sub>+</sub>] as initial value, (B) and (C), for the intervals $`(\beta_k^-,\beta_k^+)=(j_k,j_k+1)\cdot10^{-50}`$,

```math
\begin{aligned} j_0&=220620086465074607478363406457894019661027452060219,\\ j_1&=333198926658490461678437757786675431799603880206770,\\ j_2&=415009403624616994206414236832183520679637796126080,\\ j_3&=482960282015828974368840362177680934942539248400230. \end{aligned}
```

Lemma 6.1 gives four solutions with 0, 1, 2, 3 zeros, and $`2\pi\int_0^{24}u^2r\,dr`$ plus (6.2) gives their masses:

```math
11.70089652455965\ldots,\quad 77.17287927682591\ldots,\quad195.846098404871\ldots,\quad367.36207910755\ldots
```

with the bounds stated in Theorem 3. The solution without zeros is positive, so it is Q by the uniqueness theorem for positive radial solutions (Kwong; see [CGNT], Section 1). `verify_int.py` proves the same with exact integer arithmetic of Python only and another error estimate (a posteriori bound for the defect of piecewise polynomials, `CERT.md`, Lemma 5). Both programs run in less than one minute. We do not claim that the solutions with k ≥ 1 zeros are unique. ∎

### 6.2 Part (b): vortex states, d = 2

For α > 0 let v<sub>α</sub> be the solution of $`v''+\frac{2m+1}rv'-v+r^{2m}v^3=0`$, v(0) = α, v′(0) = 0, and R<sub>α</sub> = r<sup>m</sup> v<sub>α</sub>. Then $`e^{im\theta}R_\alpha=(x_1+ix_2)^mv_\alpha(|x|)`$ is real-analytic and solves $`-\Delta W+W=|W|^2W`$ on ℝ<sup>2</sup>. The analogue of Lemma 6.1 (`CERT_VORTEX.md`, Lemma 2) is: *let J = [α<sub>−</sub>,α<sub>+</sub>], r<sub>1</sub> > 0; if (A) R<sub>α</sub> > 0 on (0,r<sub>1</sub>], R<sub>α</sub>(r<sub>1</sub>) < 1, R′<sub>α</sub>(r<sub>1</sub>) < 0 for all α ∈ J; (B) R<sub>α<sub>−</sub></sub> > 0 on [r<sub>1</sub>,r<sub>−</sub>] and $`R'_{\alpha_-}(r_-)>0`$ for some r<sub>−</sub> > r<sub>1</sub>; (C) R′<sub>α<sub>+</sub></sub> < 0 on [r<sub>1</sub>,r<sub>+</sub>] and $`R_{\alpha_+}(r_+)<0`$ for some r<sub>+</sub> > r<sub>1</sub>; then for some $`\alpha^*\in(\alpha_-,\alpha_+)`$ the function R = R<sub>α<sup>\*</sup></sub> is positive on (0,∞), decreasing on [r<sub>1</sub>,∞), $`e^{im\theta}R\in𝒮(ℝ^2)`$, and (6.2) holds for R with $`\kappa=(1-R(r_1)^2)^{1/2}`$.* The proof is the same connectedness argument, with the first zero of R′<sub>α</sub> or R<sub>α</sub> after r<sub>1</sub> (the energy ℋ is not monotone here and is not used). The programs verify (A), (B), (C) for intervals [α<sub>−</sub>,α<sub>+</sub>] of length 10<sup>−50</sup> and $`r_1\in\{26,28,28,30\}`$, and enclose $`2\pi\int_0^{r_1}R^2r\,dr`$ for all α ∈ J:

```math
M(W^{[m]})=48.29834985\ldots,\quad 89.75207171\ldots,\quad132.42338296\ldots,\quad175.50421586\ldots\qquad(m=1,2,3,4).
```

We do not claim that W<sup>[m]</sup> is the state W<sub>m</sub> of Theorem 2 (this would follow from the uniqueness theorem of Mizumachi for positive vortex profiles, Differential Integral Equations 18 (2005), Theorem 1.1, which we have seen only as text returned by a search tool).

### 6.3 Part (c): radial states, d = 3, 4

The equation is $`u''+\frac{d-1}ru'-u+|u|^{4/d}u=0`$, u(0) = β, u′(0) = 0. Lemma 6.1 holds with $`ℋ=\frac12u'^2-\frac12u^2+\frac{|u|^{p+1}}{p+1}`$, $`\kappa=(1-\frac2{p+1}|u(r_1)|^{p-1})^{1/2}`$ and an obvious change of (6.2) (`CERT_d34.md`, Lemma 2). The new point is that |u|<sup>4/d</sup> u is not smooth at the zeros of u. The first program uses polynomial approximations P of u and Z of |u|<sup>4/d</sup> u with an a posteriori bound for the defect, steps on which u has no zero, and at each zero one very short step on which the nonlinear term is simply estimated. The second program uses on each side of a zero r<sub>0</sub> a polynomial in $`|r-r_0|^{1/3}`$ (d = 3) or in r−r<sub>0</sub> (d = 4). The intervals for β have length 10<sup>−24</sup>, r<sub>1</sub> = 16, and

```math
\|Q\|^2=63.783115784\ldots,\ M=473.6964932\ldots,\ 1533.44709\ldots\ (d=3);\qquad \|Q\|^2=408.85688668\ldots,\ M=2894.809972\ldots,\ 10414.23319\ldots\ (d=4).
```

The solutions without zeros are Q, again by uniqueness of positive radial solutions. ∎

---

## 7. Proof of Corollary 5

Merle [Mer] proved: given distinct points $`x_1,\dots,x_k\inℝ^d`$ and radial solutions Q<sub>1</sub>, …, Q<sub>k</sub> of (BS) there is an H<sup>1</sup> solution u of (NLS) which blows up at a finite time T with $`\|u(t)\|_{L^2(B(x_i,R))}\to\|Q_i\|`$ for all small R and $`\|u(t)\|_{L^2(ℝ^d\setminus\bigcup B(x_i,R))}\to0`$ (Theorem, p. 225); "We only need that the functions Q<sub>i</sub> are solutions of Eq. (5) and decrease exponentially at infinity" (Remark 2, p. 225). Hence $`|u(t)|^2dx\rightharpoonup\sum\|Q_i\|^2\delta_{x_i}`$ (Corollary 3, p. 227). We use this with $`Q_i\in\{Q\}\cup\{W_m:m\ge m_d\}`$; these functions decay exponentially by [Caz], Theorem 8.1.1. So every element of

```math
S=\{\text{finite sums of elements of }\{\|Q\|^2\}\cup\{M_m:m\ge m_d\}\}
```

is the mass of a solution as in Corollary 5. It remains to show that S meets every interval of length η in some half-line.

Let $`\varepsilon_m=M_m-c_dm`$. The numbers $`\Delta_m=M_{m+2}+M_m-2M_{m+1}=\varepsilon_{m+2}+\varepsilon_m-2\varepsilon_{m+1}`$ tend to 0. They are not 0 for all large m: otherwise ε<sub>m</sub> would be an affine function of m for large m which tends to 0, so ε<sub>m</sub> = 0, but ε<sub>m</sub> > 0 for large m. So there is m with 0 < |Δ<sub>m</sub>| < η, and hence there are α, β ∈ S with 0 < α−β < η. For an integer $`k\ge k_0:=\lceil\beta/(\alpha-\beta)\rceil`$, k ≥ 1, the numbers (k−i)β+iα, 0 ≤ i ≤ k, belong to S; they run from kβ to kα ≥ (k+1)β with steps α−β < η. So S meets every interval of length η in [X,∞), X = max(k<sub>0</sub>,1)β. ∎

(For d = 2 one can use the W<sub>m</sub>, m ≥ 1, of Theorem 2.)

---

## 8. Dimension one, and the refined question

**Proposition 6 (d = 1; known).** *Every bound state in dimension one is $`e^{i\gamma}Q(\cdot-x_0)`$.* ([Caz], Theorem 8.1.6; [CGNT], Section 1.)

*Proof.* W ∈ C<sup>2</sup>, W, W′ → 0 at ±∞. $`(\mathrm{Im}\,W'\overline W)'=\mathrm{Im}\,W''\overline W=0`$, so Im W′W̅ = 0; and $`|W'|^2-|W|^2+\frac13|W|^6=0`$. If W vanished at a point, so would W′, and W ≡ 0. So W = e<sup>iγ(y)</sup> f with f > 0, f<sup>2</sup>γ′ = 0, γ is constant and f = Q(·−x<sub>0</sub>). ∎

So for d = 1 the mechanism of this note gives only the mass ‖Q‖<sup>2</sup> at one point, and with Merle's theorem k‖Q‖<sup>2</sup> at k points. There is no contradiction to the question as quoted. In the other direction the following is known for d = 1: if $`\|Q\|^2<\|u_0\|^2<\|Q\|^2+\alpha^*`$ and u blows up in finite time, the concentrated mass is exactly ‖Q‖<sup>2</sup> ([MR], Theorem 2; for N = 1 without the unproved "Spectral Property"). We did not find a proof or a disproof for larger masses in d = 1. The next proposition shows what a counterexample would need.

**Pseudo-conformal frame.** If u ∈ C([−1,0); Σ) solves (NLS), then v defined by

```math
u(t,x)=|t|^{-d/2}\,v\Big(\frac1{|t|},\frac x{|t|}\Big)e^{-i|x|^2/(4|t|)}\qquad(8.1)
```

is a solution v ∈ C([1,∞); Σ) of (NLS), and conversely; |u(t)|<sup>2</sup>dx is the image of |v(s)|<sup>2</sup>dy, s = 1/|t|, under y ↦ y/s. So for data in Σ the masses concentrated at blow-up are exactly the masses which *global* solutions v keep in regions $`|y-x_js|=o(s)`$ as s → ∞.

**Proposition 7 (what soliton resolution would give).** *Let d ≥ 1 and let u, v be as in (8.1). Assume that there are bound states W<sub>1</sub>, …, W<sub>J</sub> (J ≥ 0), functions λ<sub>j</sub>(s) > 0, y<sub>j</sub>(s) ∈ ℝ<sup>d</sup>, real functions Θ<sub>j</sub>(s,·) and v<sub>+</sub> ∈ L<sup>2</sup> with*

```math
\Big\|v(s)-\sum_{j=1}^Jg_j(s)-e^{is\Delta}v_+\Big\|\to0,\qquad g_j(s,y)=e^{i\Theta_j(s,y)}\lambda_j(s)^{-d/2}W_j\Big(\frac{y-y_j(s)}{\lambda_j(s)}\Big),
```

*$`\int|g_j(s)||g_k(s)|dy\to0`$ for j ≠ k, λ<sub>j</sub>(s)/s → 0 and $`y_j(s)/s\to x_j\inℝ^d`$ as s → ∞. Then $`|u(t)|^2dx\rightharpoonup\sum_jM(W_j)\delta_{x_j}+|u^*|^2dx`$ as t ↑ 0, with some u<sup>\*</sup> ∈ L<sup>2</sup>. In particular every concentrated mass is a finite sum of masses of bound states, and for d = 1 it is an integer multiple of ‖Q‖<sup>2</sup>.*

*Proof.* Let 𝒫<sub>s</sub> be the unitary map $`g\mapsto s^{d/2}g(sx)e^{-is|x|^2/4}`$ of L<sup>2</sup>, so u(t) = 𝒫<sub>s</sub> v(s). From $`e^{is\Delta}v_+(y)=(4\pi is)^{-d/2}e^{i|y|^2/(4s)}\int e^{-iy\cdot y'/(2s)}e^{i|y'|^2/(4s)}v_+(y')dy'`$ we get $`𝒫_se^{is\Delta}v_+(x)=(4\pi i)^{-d/2}\int e^{-ix\cdot y'/2}e^{i|y'|^2/(4s)}v_+(y')dy'`$, which converges in L<sup>2</sup> to a function u<sup>\*</sup>. $`|𝒫_sg_j|^2dx`$ is the image of |g<sub>j</sub>|<sup>2</sup>dy under y ↦ y/s, so it converges to $`M(W_j)\delta_{x_j}`$. The mixed terms tend to 0: $`\int|𝒫_sg_j||𝒫_sg_k|=\int|g_j||g_k|\to0`$, and $`\int|𝒫_sg_j||u^*|\le\|g_j\|\|u^*\|_{L^2(B(x_j,\delta))}+\|𝒫_sg_j\|_{L^2(ℝ^d\setminus B(x_j,\delta))}\|u^*\|`$, where the second term tends to 0 for fixed δ and the first is small with δ. ∎

So for Σ data and d = 1 a positive answer to the question as quoted would follow from soliton resolution, and a counterexample would need a global solution of the quintic equation with a part which does not disperse and is not a sum of modulated copies of Q (for example a breather). We could not exclude or construct such a solution. We have no unconditional new result for d = 1.

**Refined question.** For d ≥ 2 the natural form of "quantisation" is: *is every concentrated mass a finite sum of masses of bound states?* This is how the word is used in Raphaël's lecture notes and in Colliander's talk (Section 11). By Proposition 7 it would follow from soliton resolution. Our results are consistent with it and do not decide it. The next remark shows that it is a real restriction, at least for d = 2.

**Proposition 8.** *For d = 2 the set of masses of all bound states is countable.*

*Proof.* On the real Hilbert space $`𝖷=H^1(ℝ^2;ℂ)`$ let $`ℰ(W)=\frac12\|W\|_{H^1}^2-\frac14\int|W|^4`$, a continuous polynomial. For a critical point W<sub>0</sub>, $`D^2ℰ(W_0)=I-K`$ with K compact (W<sub>0</sub> is bounded and tends to 0 at infinity). By the analytic Lyapunov–Schmidt reduction there are a neighbourhood 𝒪 of W<sub>0</sub> and a real-analytic function g near 0 in the finite-dimensional space ker D<sup>2</sup>ℰ(W<sub>0</sub>) such that to each critical point W ∈ 𝒪 of ℰ there belongs a critical point ξ of g with ℰ(W) = g(ξ), and g(0) = ℰ(W<sub>0</sub>). By the Łojasiewicz inequality $`|g(\xi)-g(0)|^\theta\le C|\nabla g(\xi)|`$ near 0, so ℰ(W) = ℰ(W<sub>0</sub>) for all critical points W in a (smaller) neighbourhood of W<sub>0</sub>. As 𝖷 is separable, countably many such neighbourhoods cover the set of critical points. So ℰ takes only countably many values on it, and M(W) = 2ℰ(W) for bound states. ∎

So for d = 2 explicit solutions of the form (2.1), and Merle's solutions built on bound states, give only countably many masses. We do not know a solution whose concentrated mass is outside this countable set (closed under finite sums), and we do not know whether the masses form a continuum in any dimension.

---

## 9. What this does and does not settle

**Settled (if the proofs are correct).**

1. *The question as quoted ("whether the concentration of mass is of the form k‖Q‖<sup>2</sup>, k ∈ ℤ<sub>+</sub>") has the answer "no" in every dimension d ≥ 2*, even for Schwartz data, one blow-up point, and no residual mass. The unit ‖Q‖<sup>2</sup> cannot be repaired by another unit q, nor by finitely many arithmetic progressions. For d ≥ 4 the set of these masses is even dense modulo every q > 0 (Corollary 10).
2. For d = 2, 3, 4 the answer is "no" already for *radial* data (Theorem 3(a), (c); this depends on a computer; for d = 3, 4 the data are of class C<sup>2</sup> and not Schwartz functions). For d = 2 there are explicit examples with angular momentum (Theorem 3(b)).
3. In d ≥ 2 the total masses that can be concentrated at finitely many points have no gaps of fixed size near infinity (Corollary 5).
4. For d = 2 each of these masses is also concentrated by an infinite-dimensional family of solutions which leave a non-trivial regular part z<sup>\*</sup> (Theorem 11).

**Not settled.**

1. *Dimension d = 1.* The only bound state is Q; see Section 8.
2. *The refined question*: is each concentrated mass a finite sum of masses of bound states? Open in every dimension, for general data.
3. *The conjecture of Merle and Raphaël* asks for finitely many points x<sub>i</sub> with masses m<sub>i</sub> ∈ [‖Q‖<sup>2</sup>,∞) and strong L<sup>2</sup> convergence outside these points. Our examples are of this type. So they do not contradict it. (A proof for all finite-time H<sup>1</sup> blow-up solutions is announced in the preprint [Zh] of December 2026, which we did not check; that paper says itself that its mass condition "is not an integer-multiple quantization statement".)
4. *Stable or generic blow-up.* We say nothing about the masses concentrated by an open set of data. For $`\|Q\|^2<\|u_0\|^2<\|Q\|^2+\alpha^*`$ the concentrated mass is exactly ‖Q‖<sup>2</sup> ([MR], for N ≥ 2 under the Spectral Property). The solutions used here are special solutions; we have not studied their stability. (The family in Theorem 11 is infinite-dimensional, but we do not know whether its data form a set of finite codimension.)
5. *Small masses.* The smallest quotient that occurs in this note is 4.1277… (d = 2, m = 1). We say nothing about possible concentrated masses between ‖Q‖<sup>2</sup> and this value.
6. *Several bubbles at one point.* We do not know whether, e.g., M<sub>m</sub>+M<sub>m′</sub> can be concentrated at *one* point. (For K ground states in d = 2, K‖Q‖<sup>2</sup> at one point is a theorem of Martel and Raphaël [MaR].)
7. *Other excited states.* We do not claim that the mass of *every* excited state is different from the integer multiples of ‖Q‖<sup>2</sup>. There are nonradial real bound states whose masses come arbitrarily close to integer multiples: Musso, Pacard and Wei ([MPW], Theorem 1.2) construct for N ≥ 2, k ≥ 7 solutions u with $`E(u)=k(m+2n)E(w)+o(1)`$, w the ground state; here E = ½M, so $`M(u)=k(m+2n)\|Q\|^2+o(1)`$. Whether the masses are equal to multiples is not said there.
8. For d = 2, 3 we know that ℳ<sub>d</sub> is dense modulo q only for q outside a countable set (Remark 3.3).
9. The number m<sub>d</sub> in Theorem 1 is not explicit for d ≥ 3. For d ≥ 5 we do not give an explicit example, and for d = 3, 4 the explicit examples have limited smoothness.
10. We have not seen the original text of Bourgain's problem (GAFA 2000). If it contains a restriction (for example to d = 1, to generic data or to data near Q), the statement "the answer is no" applies only to the version quoted by Barbu–Röckner–Zhang and Röckner–Su–Zhang.

---

## 10. The second half of the question: stability of the Bourgain–Wang solutions

Sections 10.1 to 10.3 are a summary of the literature; we prove nothing new here. Section 10.4 quotes theorems which are proved in two separate notes.

### 10.1 What is asked

The last paragraph of the introduction of [BW] (p. 201) reads: "There is no doubt that elaborating the techniques presented here and an appropriate scattering theory should also lead to general stability of solutions of (1.1) nearby R̃, provided we restrict data to appropriate finite codimensional spaces." Here R̃ is the pseudo-conformal blow-up solution, i.e. (2.1) with W = Q up to symmetries. No space, no codimension and no notion of stability is fixed. Two different statements are called "finite codimensional stability" in the literature:

* **(F), final data.** For every small regular profile ϕ in a closed subspace of finite codimension (ϕ vanishes to high order at the blow-up point) there is a solution $`u=\widetilde R+z_\phi+o(1)`$, t ↑ 0, where z<sub>ϕ</sub> solves (NLS) with z<sub>ϕ</sub>(0) = ϕ.
* **(I), initial data.** In a fixed space of initial data, the data near R̃(t<sub>0</sub>), t<sub>0</sub> < 0, which lead to a blow-up like R̃ contain (or are) a set or a manifold of finite codimension.

We read the sentence of Bourgain and Wang as (I).

### 10.2 What is proved

| Result | d | Content |
|---|---|---|
| Bourgain–Wang [BW], Theorem 1′ (1997) | 1, 2 | (F) for ϕ in $`P_{A_1}=\{\phi\in H^{A_1}:\langle x\rangle^{A_1}\phi\in L^2,\ D^\alpha\phi(0)=0\ \text{for}\ \vert \alpha\vert <A_1-[d/2]\}`$, with an error O(\|t\|<sup>A</sup>) in X<sub>A</sub>, A < A<sub>1</sub>. The dependence on ϕ is Lipschitz from X<sub>A<sub>1</sub></sub> to X<sub>A</sub> ((3.47), p. 209). Because of the loss A<sub>1</sub> > A this does not give a manifold in one fixed space of initial data |
| Krieger–Schlag [KS], Theorem 1.3 (2009) | 1 | The only result of type (I) that we found in the literature. Given radiation U(0), small in the norm $`\sup_{k\le N}\Vert \langle x\rangle^{100}\partial_x^kU\Vert _{L^1\cap L^2}`$ and orthogonal to six directions, and given five parameters of symmetries, *there exist* six corrections $`\tilde\lambda_i=O(\vert \vert \vert U(0)\vert \vert \vert ^2)`$ along the generalised kernel such that the corrected datum blows up like R̃. The count of parameters gives codimension one. All spectral facts used are proved. The corrections come from the Schauder–Tikhonov theorem: neither uniqueness nor continuous dependence is known, and the authors say (remark after the theorem) that Perelman's conjecture, a manifold of codimension one, does not follow. The words "in the measurable category" occur only in the abstract |
| Merle–Raphaël–Szeftel [MRS], Theorem 1.2 (2013) | 2 | *Instability.* For small radial profiles z<sup>\*</sup>, flat at 0, there is a continuous curve Γ: [−1,1] → Σ of data through the Bourgain–Wang solution, such that the solutions on one side are global and scatter in both time directions, and those on the other side blow up in the log–log regime. (The log–log side uses results which need the Merle–Raphaël spectral property, see [MMRS], Section 2.) No upper bound for the codimension is proved; codimension one is called a conjecture |
| Röckner–Su–Zhang [RSZ1], Theorem 1.4 | 1, 2 | (F) at K points, with fewer conditions, and uniqueness in a class of solutions with a rate of convergence |
| Martel–Naumkin [MN], Theorem 1 (2022) | 1 | A solution with u(t)−S(t) → r<sup>\*</sup> and $`r^*(x)=\vert x\vert +i\kappa x^2`$ near 0. So the residue need not be flat |

For comparison: for the critical generalised KdV equation there is a C<sup>1</sup> manifold of codimension one of data which converge to the soliton ([MMNR], Theorem 1.5), and for the self-dual Chern–Simons–Schrödinger equation with equivariance m ≥ 3 a locally Lipschitz manifold of codimension one of data with pseudo-conformal blow-up ([KK], Theorem 1.3). [MMNR] write about the L<sup>2</sup>-critical NLS: "no construction of a threshold manifold has been achieved in that case".

### 10.3 What is open, as far as we could find (30 December 2026)

1. d = 1: whether the corrections of Krieger and Schlag are unique or can be chosen continuously, i.e. Perelman's conjecture (Conjecture 1.2 in [KS]). The survey [MMRS] (2014) asks in Section 2.7: "Does the set of initial data corresponding to Bourgain-Wang solutions form a codimension 1 manifold?" We found no later answer.
2. d = 2: every statement of type (I) (but see Section 10.4).
3. d ≥ 3: already the construction (F) with ϕ ≠ 0 for the local nonlinearity |u|<sup>4/d</sup> u. ([BW] has only a remark on d = 3; [MRS] write that the analysis for d = 3 "remains to be done".) The obstacle named by all authors is the low regularity of the nonlinearity.

So in the literature the second half of the question is settled in the sense (F) for d = 1, 2, partly in the sense (I) for d = 1, and it is open otherwise.

### 10.4 Two separate notes on the sense (I)

Let S be the solution (2.1) with W = Q, let N ≥ 8 be even, and let $`X_k=\{f\in H^k(ℝ^d):\langle x\rangle^kf\in L^2\}`$ for integers k ≥ 1.

**d = 1** (proved in [St1], without a computer). *There is a real-analytic submanifold ℳ of X<sub>N</sub> of real codimension exactly 2N+6 which contains S(−1), such that every solution u with u(−1) ∈ ℳ exists on [−1,0) and blows up at t = 0 like S: $`\|u(t)-S(t)\|_{X_{N/2}}\le C\|u(-1)-S(-1)\|_{X_N}`$, u(t)−S(t) → z<sup>\*</sup> in X<sub>N/2</sub>, and $`|u(t)|^2dx\rightharpoonup\|Q\|^2\delta_0+|z^*|^2dx`$. The map u(−1) ↦ z<sup>\*</sup> is one-to-one from ℳ onto a neighbourhood of 0 in $`\{z\in X_N:z^{(j)}(0)=0\ \text{for}\ j<N\}`$.*

**d = 2** (proved in [St2], computer-assisted at one point). *The same holds for the cubic equation in the plane, without any assumption of symmetry, with the codimension N(N−1)+8, with X<sub>N/2−1</sub> in place of X<sub>N/2</sub>, and with the space $`\{z\in X_N:\partial^\alpha z(0)=0\ \text{for}\ |\alpha|\le N-2\}`$.* The proof uses the Spectral Property for d = 2, a refereed computer-assisted result ([FMR], Theorem 2); the numerical errors are not bounded rigorously in [FMR]. A complete proof of it in which all computations have rigorous error bounds is given in the separate document [St3]. Everything else is proved in [St2].

So for d = 1, 2 the second half of the question has a positive answer in the sense (I), with a manifold in one fixed space of initial data. In these theorems the blow-up time, the blow-up point, the scaling, the velocity and the phase are those of S, and the regular part z<sup>\*</sup> vanishes to high order at the blow-up point. It is not claimed that the codimension is optimal. The theorem of Krieger and Schlag for d = 1 (Section 10.2) does not need this flatness and, apart from the symmetries, it loses only one condition; in this respect it is stronger. Open remain codimension one (Perelman's conjecture), a manifold of data whose regular parts need not be flat at the blow-up point, and every d ≥ 3.

[St1], [St2] and [St3] were written by AI agents and audited by other AI agents, who found no mathematical error. They are not refereed, and no human has checked them.

---

## 11. Credits, and what we found in the literature

The search was done on 30 December 2026 (arXiv including the listings of November and December 2026, Zenodo, Hexagon, zbMATH, HAL, Crossref, authors' pages). Detailed reports with quotations are in `lit/`.

**Excited states give larger concentrated masses.** This is due to Merle [Mer]. Merle and Raphaël [MR] write (p. 7 of the preprint): "The set ℳ of admissible focused mass m<sub>i</sub> for N ≥ 2 is known to contain the unbounded set of the L<sup>2</sup> masses of excited bound states Q<sub>i</sub> solutions to (4), see for example [9]. These are the only known examples." ([9] is [Mer].) Their conjecture asks only for m<sub>i</sub> ≥ ∫Q<sup>2</sup>. In Raphaël's lecture notes [Ra] (pp. 11–12) the mass $`|Q_i|_{L^2}`$ is called "quantized but arbitrarily large", and in a talk of Colliander [Col] (p. 5) "Concentrated mass amounts are quantized" is explained by "ground and excited state profiles". So "quantised" is often meant in the sense of the refined question of Section 8.

**Integer multiples.** The version with k‖Q‖<sup>2</sup>, k ∈ ℤ<sub>+</sub>, is known to us only from [BRZ] and [RSZ]. We found no text which says that excited states answer it, and no proof that the mass of some bound state is not an integer multiple of ‖Q‖<sup>2</sup>. Zhang [Zh] writes about his decomposition theorem: "The mass condition is only the lower bound m<sub>j</sub> ≥ M<sub>Q</sub> for each atom; it is not an integer-multiple quantization statement."

**Vortex states.** The ansatz e<sup>imθ</sup> R, also with several angular momenta $`e^{i(m_1\theta_1+\dots+m_k\theta_k)}R(r_1,\dots,r_k,x_n)`$, goes back to P.-L. Lions (1986). We have not seen that paper; according to [CGNT], p. 31, he proves the existence of energy minimising solutions in each such class (the reports about the assumptions are not uniform). For d = 2 existence for all m, also with nodes, is due to Iaia and Warchall [IW]. For d = 3 existence of least-energy solutions of this form, for all m, is contained in Theorem 1.1 of Clapp and Szulkin [CS] (with s = 0). So the existence parts of Theorems 1, 2 and 9 are not claimed to be new. For d = 2 the concentration on the circle r = √2 m is due to Mizumachi [Miz], Theorem 1, after a formal analysis of Pego and Warchall [PW]; his error bounds imply $`M_m=8\sqrt3\,\pi m+O(1)`$, which is not enough for Lemma 3.1. The approximation M<sub>m</sub> ≈ 8√3 πm was found formally by Fibich and Gavish [FG], [FG2], who also proved that M<sub>m</sub> increases with m ([FG2], Corollary 16) and that M<sub>m</sub> is the smallest mass for which data e<sup>imθ</sup> A<sub>0</sub>(r) can blow up ([FG2], Theorem 10), who noted that the explicit solution (2.1) with W = W<sub>m</sub> has the mass M<sub>m</sub> ([FG2], Remark 14; also [SZ], p. 5), and who computed the ratios $`4.12,\ 7.65,\ 11.3,\ 15.0,\ 18.7,\ 22.4`$, m = 1, …, 6 ([FG], Table I). For m = 1 a trial function gives M<sub>1</sub> ≤ 16π (this is in substance in [FG2], p. 2710), which is better than the upper bound of Theorem 2. For d ≥ 3 we did not find the concentration statement for the autonomous equation, but the function $`\tau(1+\tau^{-2})^{3/2}`$ and the reduction method are the usual ones: compare Ambrosetti–Malchiodi–Ni [AMN], Bonheure–Di Cosmo–Van Schaftingen [BDV], Bonheure–Cingolani–Nys [BCN]. We did not find the second term c<sub>d</sub>′/m, the two-sided bound of Theorem 2, the expansion (A.1), or the certified masses of Theorem 3 anywhere.

**Stability of these examples.** Within data e<sup>iθ</sup> A<sub>0</sub>(r), d = 2, Simpson and Zwiers [SZ] prove (with a numerically assisted spectral property) that log–log blow-up with the profile W<sub>1</sub> occurs for an open set of data of this class. So the mass M<sub>1</sub> is concentrated in a stable way within this class. We do not use this.

**Blow-up with a residual (Theorem 11).** For the ground state, d = 1, 2: Bourgain and Wang [BW]. For other bound states we did not find such a statement. The linear estimate which we use is due to Lin and Zeng [LZ].

**Several bubbles at one point.** For d = 2 and every K ≥ 2, K‖Q‖<sup>2</sup> at one point: Martel and Raphaël [MaR].

---

## 12. Numerical values (not part of any proof)

* d = 2, M<sub>m</sub>/‖Q‖<sup>2</sup>: $`4.12775,\ 7.67053,\ 11.31737,\ 14.99921,\ 18.69613,\ 22.40077`$ for m = 1, …, 6 and 37.25061 for m = 10. For m ≤ 4 the certified values of Theorem 3(b) agree with these numbers. $`m\,(M_m-8\sqrt3\,\pi m)\to5.538`$, in agreement with (5.15).
* The constants of Theorem 1: c<sub>3</sub> = 228.121, c<sub>4</sub> = 1425.44, c<sub>5</sub> = 10147.7, c<sub>6</sub> = 80120.6; $`c_d'=28.907,\ 180.14,\ 1279.9,\ 10090`$ from (5.15) for d = 3, 4, 5, 6. Direct numerical solutions of the reduced elliptic equation give $`28.91,\ 179.9,\ 1280.1,\ 10092`$.

* Theorem 9: see Remark A.1.

These computations were made to test Theorem 1, Theorem 9 and the constants.

---

## 13. Files

`cert/`: `CERT.md`, `certificate.json`, `verify_arb.py`, `verify_int.py` (Theorem 3(a)); `CERT_VORTEX.md`, `certificate_vortex.json`, `verify_vortex_arb.py`, `verify_vortex_int.py` (Theorem 3(b)); `CERT_d34.md`, `certificate_d34.json`, `verify_d34_arb.py`, `verify_d34_second.py`, `METHOD_d34_second.md` (Theorem 3(c)); the printed outputs; the reports of an internal referee with further programs in `cert/referee/` and `cert/referee_vortex/`. The folders `num/` (`explicit_m.py` for Remark 3.2, `vortex2d.py` and `ring_d.py` for Section 12, `two_momenta_d4.py` for Remark A.1) and `lit/` (literature reports L1, L2, L3) are not published; no proof uses them, and the audit has its own programs for Remark 3.2 and Section 12 in `checks/audit/`. All programs are started without arguments, e.g. `python3 verify_int.py`; those with `arb` in the name need python-flint.

---

## Appendix A. Two angular momenta: for d ≥ 4 the masses are dense modulo every q > 0

For d ≥ 4 there is a second family of states, with two parameters. It gives more than Corollary 4: not even the fractional parts of the quotients (mass)/q are restricted, whatever the unit q is.

Write $`x=(\rho_1e^{i\theta_1},\rho_2e^{i\theta_2},z)\inℝ^2\timesℝ^2\timesℝ^{d-4}`$ (no z if d = 4).

**Theorem 9.** *Let d ≥ 4. Let U be the positive radial solution of −ΔU+2U = U<sup>p</sup>, p = 1+4/d, on ℝ<sup>d−2</sup>, and $`c=8\pi^2\int_{ℝ^{d-2}}U^2`$. There is a constant $`c'\ge\frac3{32}c>0`$ with the following property. Let a<sub>1</sub>, a<sub>2</sub> ∈ ℕ. For all sufficiently large integers j (depending on a<sub>1</sub>, a<sub>2</sub>) and m<sub>1</sub> = ja<sub>1</sub>, m<sub>2</sub> = ja<sub>2</sub> equation (BS) has a solution $`W_{m_1,m_2}=e^{i(m_1\theta_1+m_2\theta_2)}R(\rho_1,\rho_2,|z|)`$, R real, R > 0 for ρ<sub>1</sub>ρ<sub>2</sub> > 0, and*

```math
M(W_{m_1,m_2})=c\,m_1m_2+c'\Big(\frac{m_1}{m_2}+\frac{m_2}{m_1}\Big)+o(1)\qquad(j\to\infty).\qquad\text{(A.1)}
```

*If 2m<sub>1</sub>/d and 2m<sub>2</sub>/d are integers, then $`W_{m_1,m_2}\in𝒮(ℝ^d)`$.*

**Corollary 10.** *Let d ≥ 4 and q > 0. Then ℳ<sub>d</sub> is dense modulo q: for all y ∈ ℝ, η > 0 there are M ∈ ℳ<sub>d</sub> and l ∈ ℤ with |M−y−lq| < η.*

*Proof of Corollary 10.* Let N = d/gcd(d,2). If m<sub>1</sub>, m<sub>2</sub> ∈ Nℕ, then 2m<sub>i</sub>/d ∈ ℕ, so $`M(W_{m_1,m_2})\inℳ_d`$ by Proposition 2.1.

*c/q irrational.* Take a<sub>1</sub> = a<sub>2</sub> = N. Then $`M(W)=cN^2j^2+2c'+o(1)`$. Since cN<sup>2</sup>/q is irrational, the numbers cN<sup>2</sup>j<sup>2</sup>/q are equidistributed modulo 1 (Weyl), so the numbers M(W), j ≥ j<sub>0</sub>, are dense modulo q.

*c/q = r/s with r, s ∈ ℕ.* Let a<sub>1</sub>, a<sub>2</sub> ∈ Nℕ and take only j ∈ sℕ. Then $`ca_1a_2j^2\in qℤ`$, so modulo q the masses converge to c′(t+1/t), t = a<sub>1</sub>/a<sub>2</sub>. Here t can be any positive rational number, and the numbers c′(t+1/t) are dense in [2c′,∞). Given y, choose l ∈ ℕ with y+lq > 2c′, then t with $`|c'(t+\frac1t)-y-lq|<\frac\eta2`$, then j large. ∎

*Proof of Theorem 9.* The proof is the proof of Theorem 1 with two parameters τ<sub>1</sub>, τ<sub>2</sub> instead of one. We give all statements and computations. Fix d ≥ 4 and a<sub>1</sub>, a<sub>2</sub>; constants C, c<sub>0</sub> > 0 may depend on d, a<sub>1</sub>, a<sub>2</sub>, but not on j. Let n = d−2, ε = 1/j, $`\varepsilon_i=1/m_i=\varepsilon/a_i`$, m = (m<sub>1</sub>,m<sub>2</sub>). Points of ℝ<sup>n</sup> are $`x=(x_1,x_2,z)`$, z ∈ ℝ<sup>d−4</sup>. *Symmetric* means: real, and depending on z only through |z|.

**A.1. Ground states on ℝ<sup>n</sup>.** $`1<p<1+\frac4{n-2}`$ (p < ∞ if n = 2), so (G1), (G2) of Section 5.1 hold for this n, with $`U_\omega(x)=\omega^{d/4}U_1(\sqrt\omega x)`$. A symmetric v ∈ H<sup>1</sup>(ℝ<sup>n</sup>) with L<sub>ω</sub> v = 0 is a linear combination of ∂<sub>1</sub>U<sub>ω</sub> and ∂<sub>2</sub>U<sub>ω</sub>. With A, B, P as in (G3), A+ωB = P and $`\frac{n-2}2A+\frac n2\omega B=\frac n{p+1}P`$, $`p+1=\frac{2(d+2)}d`$, n = d−2, give $`A=\frac n4\omega B`$, $`P=\frac{d+2}4\omega B`$. Moreover $`\int U_\omega^2=\omega^{d/2-n/2}b_1=\omega b_1`$, $`b_1=\int U_1^2`$. Hence

```math
\int(\partial_1U_\omega)^2=\frac\omega4\int U_\omega^2,\qquad S(\omega):=\int\Big[\tfrac12|\nabla U_\omega|^2+\tfrac\omega2U_\omega^2-\tfrac{U_\omega^{p+1}}{p+1}\Big]=\frac\omega4\int U_\omega^2=\frac{b_1}4\,\omega^2 .\qquad\text{(A.2)}
```

**A.2. The functional.** Let $`ℍ=(0,\infty)^2\timesℝ^{d-4}\ni(\rho_1,\rho_2,z)`$, $`d\mu=\frac{\rho_1\rho_2}{m_1m_2}d\rho_1d\rho_2dz`$, and let H<sub>m</sub> be the Hilbert space of all symmetric $`f\in H^1_{loc}(ℍ)`$ with

```math
\|f\|_m^2=\int_{ℍ}\Big(|\nabla f|^2+\Big(1+\frac{m_1^2}{\rho_1^2}+\frac{m_2^2}{\rho_2^2}\Big)f^2\Big)d\mu<\infty,\qquad E_m(f)=\tfrac12\|f\|_m^2-\tfrac1{p+1}\int_{ℍ}|f|^{p+1}d\mu .
```

*Claim: f ∈ H<sub>m</sub> if and only if $`W=e^{i(m_1\theta_1+m_2\theta_2)}f\in H^1(ℝ^d;ℂ)`$ (for symmetric f), $`\|W\|_{H^1}^2=4\pi^2m_1m_2\|f\|_m^2`$, and if f ≠ 0, DE<sub>m</sub>(f) = 0, then W is a bound state with*

```math
M(W)=8\pi^2m_1m_2\,E_m(f).\qquad\text{(A.3)}
```

The proof is that of Lemma 5.1. The cut-off is now $`\eta(\rho_1/\delta)\eta(\rho_2/\delta)`$, whose gradient is bounded by $`C(\rho_1^{-1}1_{\rho_1<\delta}+\rho_2^{-1}1_{\rho_2<\delta})`$, and $`W/\rho_1,W/\rho_2\in L^2`$. The group 𝒢 is generated by $`\Phi\mapsto e^{-im_1\alpha}\Phi(\rho_1e^{i(\theta_1+\alpha)},\rho_2e^{i\theta_2},z)`$, the same map for the second variable, the rotations of z, and $`\Phi\mapsto\overline{\Phi(\rho_1e^{-i\theta_1},\rho_2e^{-i\theta_2},z)}`$; its fixed points are the functions $`e^{i(m_1\theta_1+m_2\theta_2)}g`$, g ∈ H<sub>m</sub>. The identity ℰ(W) = ½M(W) was proved in Lemma 5.1 for every bound state.

**A.3. Uniform Sobolev inequality.** *There is C<sub>0</sub> = C<sub>0</sub>(d) with $`\int_{ℍ}|f|^{p+1}d\mu\le C_0\|f\|_m^{p+1}`$ for all m<sub>1</sub>, m<sub>2</sub> ≥ 1, f ∈ H<sub>m</sub>.*

*Proof.* For $`\kappa=(\kappa_1,\kappa_2)\in\{0,1,2,\dots\}^2`$ let $`S_\kappa=(\kappa_1,\kappa_1+1)\times(\kappa_2,\kappa_2+1)\timesℝ^{d-4}`$, let A<sub>κ</sub> be the part of ‖f‖<sub>m</sub><sup>2</sup> which comes from S<sub>κ</sub>, and $`X_i=\kappa_i/m_i`$. We show $`\int_{S_\kappa}|f|^{p+1}d\mu\le CA_\kappa^{(p+1)/2}`$ with C = C(d); then we sum over κ. The Gagliardo–Nirenberg inequality on $`(0,1)^{D-l}\timesℝ^{l}`$, or on a product of unit discs, unit intervals and ℝ<sup>l</sup>, of dimension $`D\in\{d-2,d-1,d\}`$ is

```math
\int|g|^{p+1}\le C\Big(\int|\nabla g|^2+g^2\Big)^{\frac Dd}\Big(\int g^2\Big)^{\frac{d+2-D}d}.
```

*Both κ<sub>i</sub> ≥ 1 (D = d−2).* On S<sub>κ</sub> the density of μ is between X<sub>1</sub>X<sub>2</sub> and 4X<sub>1</sub>X<sub>2</sub>, and $`1+\sum m_i^2/\rho_i^2\ge\frac14w`$, $`w=1+X_1^{-2}+X_2^{-2}`$. So $`\int_{S_\kappa}(|\nabla f|^2+f^2)d\rho dz\le A_\kappa/(X_1X_2)`$, $`\int_{S_\kappa}f^2d\rho dz\le4A_\kappa/(X_1X_2w)`$, and

```math
\int_{S_\kappa}|f|^{p+1}d\mu\le CX_1X_2\Big(\frac{A_\kappa}{X_1X_2}\Big)^{\frac{d-2}d}\Big(\frac{A_\kappa}{X_1X_2w}\Big)^{\frac4d}=C\big(X_1X_2w^2\big)^{-\frac2d}A_\kappa^{\frac{p+1}2}.
```

Here $`X_1X_2w^2\ge1`$: this is clear if X<sub>1</sub>X<sub>2</sub> ≥ 1; if X<sub>1</sub>X<sub>2</sub> < 1, then $`w\ge X_1^{-2}+X_2^{-2}\ge2(X_1X_2)^{-1}`$.

*κ<sub>1</sub> = 0, κ<sub>2</sub> ≥ 1 (D = d−1).* Put $`\Phi(Y,x_2,z)=f(|Y|,x_2,z)`$, Y ∈ ℝ<sup>2</sup>, |Y| < 1 (in H<sup>1</sup> by the cut-off argument). On S<sub>κ</sub>, ρ<sub>2</sub>/(m<sub>1</sub>m<sub>2</sub>) is between X<sub>2</sub>/m<sub>1</sub> and 2X<sub>2</sub>/m<sub>1</sub>, and $`1+\sum m_i^2/\rho_i^2\ge\frac14w`$, $`w=1+m_1^2+X_2^{-2}`$. So $`\int(|\nabla\Phi|^2+\Phi^2)\le CA_\kappa m_1/X_2`$, $`\int\Phi^2\le CA_\kappa m_1/(X_2w)`$, and

```math
\int_{S_\kappa}|f|^{p+1}d\mu\le C\frac{X_2}{m_1}\Big(\frac{m_1A_\kappa}{X_2}\Big)^{\frac{d-1}d}\Big(\frac{m_1A_\kappa}{X_2w}\Big)^{\frac3d}=C\Big(\frac{X_2^2w^3}{m_1^2}\Big)^{-\frac1d}A_\kappa^{\frac{p+1}2},\qquad\frac{X_2^2w^3}{m_1^2}\ge\frac{X_2^2\,m_1^4X_2^{-2}}{m_1^2}=m_1^2\ge1 .
```

The case κ<sub>2</sub> = 0, κ<sub>1</sub> ≥ 1 is the same.

*κ = (0,0) (D = d).* With $`\Phi(Y_1,Y_2,z)=f(|Y_1|,|Y_2|,z)`$: $`\int(|\nabla\Phi|^2+\Phi^2)\le Cm_1m_2A_\kappa`$, and $`\int\Phi^2\le C\frac{m_1m_2}{m_1^2+m_2^2}A_\kappa\le CA_\kappa`$. So $`\int_{S_\kappa}|f|^{p+1}d\mu\le\frac C{m_1m_2}\cdot m_1m_2A_\kappa\cdot A_\kappa^{2/d}`$. ∎

As in Section 5.3, E<sub>m</sub> ∈ C<sup>2</sup>(H<sub>m</sub>) and (5.4) holds with $`\sigma=\min(1,\frac4d)`$.

**A.4. Approximate solutions.** Let $`𝖪=[1,2]^2\ni\tau=(\tau_1,\tau_2)`$, χ as in Section 5.4, and

```math
(𝒯_\tau g)(\rho_1,\rho_2,z)=\chi(\tfrac{\rho_1}{m_1})\chi(\tfrac{\rho_2}{m_2})\,g(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z),\qquad\omega(\tau)=1+\tau_1^{-2}+\tau_2^{-2},
```
```math
U_\tau=U_{\omega(\tau)},\quad L_\tau=L_{\omega(\tau)},\quad Z_\tau=𝒯_\tau U_\tau,\quad\zeta_{i,\tau}=𝒯_\tau\partial_iU_\tau,\quad h_{i,\tau}=-\partial_iU_\tau-2\tau_i^{-2}x_iU_\tau\qquad(i=1,2).
```

On the support of 𝒯<sub>τ</sub> g the weights in ‖·‖<sub>m</sub> are bounded above and below by positive constants. With $`x=(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z)`$ we have $`\rho_i/m_i=t_i:=\tau_i+\varepsilon_ix_i`$. In the next formulas (·)χg stands for $`\int(\cdot)(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z)\,\chi(\frac{\rho_1}{m_1})\chi(\frac{\rho_2}{m_2})\,g\,d\rho dz`$. *Let $`s_0(\tau)=\tau_1\tau_2S(\omega(\tau))`$. Uniformly in τ ∈ 𝖪, for g ∈ H<sub>m</sub> and symmetric Φ ∈ C<sup>2</sup>(ℝ<sup>n</sup>) with $`|\partial^\alpha\Phi|\le Ke^{-c_0|x|}`$, |α| ≤ 2,*

```math
E_m(Z_\tau)=s_0(\tau)+\tfrac12\Big(\varepsilon_1^2\frac{\tau_2}{\tau_1^3}+\varepsilon_2^2\frac{\tau_1}{\tau_2^3}\Big)\int x_1^2U_\tau^2\,dx+O(\varepsilon^3),\qquad\text{(A.4)}
```
```math
DE_m(Z_\tau)g=\int\big(\varepsilon_1\tau_2h_{1,\tau}+\varepsilon_2\tau_1h_{2,\tau}\big)\chi g+O(\varepsilon^2)\|g\|_m,\qquad\text{(A.5)}
```
```math
D^2E_m(Z_\tau)[𝒯_\tau\Phi,g]=\tau_1\tau_2\int(L_\tau\Phi)\chi g+O(\varepsilon)\|g\|_m,\qquad D^2E_m(Z_\tau)[\zeta_{i,\tau},g]=O(\varepsilon)\|g\|_m.\qquad\text{(A.6)}
```

*Proof.* As for Lemma 5.3, only the region |x<sub>1</sub>| ≤ m<sub>1</sub>/4, |x<sub>2</sub>| ≤ m<sub>2</sub>/4 matters, where χ = 1. (A.4): the integrand is $`t_1t_2[\frac12|\nabla U_\tau|^2-\frac{U_\tau^{p+1}}{p+1}]+\frac12U_\tau^2[t_1t_2+\frac{t_2}{t_1}+\frac{t_1}{t_2}]`$. Here $`t_1t_2=\tau_1\tau_2+`$ terms which are odd in x<sub>1</sub> or in x<sub>2</sub>, and

```math
\frac{t_2}{t_1}=\frac{\tau_2}{\tau_1}+\varepsilon_1^2x_1^2\frac{\tau_2}{\tau_1^3}+(\text{terms odd in }x_1\text{ or in }x_2)+O(\varepsilon^3(1+|x|)^4),
```

and the same for t<sub>1</sub>/t<sub>2</sub>. The odd terms integrate to 0, and $`\tau_1\tau_2+\frac{\tau_2}{\tau_1}+\frac{\tau_1}{\tau_2}=\tau_1\tau_2\omega(\tau)`$. (A.5): after an integration by parts the factor of g is

```math
t_1t_2\Big[-\sum_i\frac{\varepsilon_i}{t_i}\partial_iU_\tau+\sum_i(t_i^{-2}-\tau_i^{-2})U_\tau\Big]=\tau_1\tau_2\sum_i\varepsilon_i\big[-\tau_i^{-1}\partial_iU_\tau-2\tau_i^{-3}x_iU_\tau\big]+O\big(\varepsilon^2(1+|x|)^4(|\nabla U_\tau|+U_\tau)\big),
```

and $`\tau_1\tau_2\tau_i^{-1}[\cdots]`$ gives (A.5). (A.6): the factor of g is $`t_1t_2(-\Delta\Phi+(1+t_1^{-2}+t_2^{-2})\Phi-pU_\tau^{p-1}\Phi)-\varepsilon_1t_2\partial_1\Phi-\varepsilon_2t_1\partial_2\Phi`$. ∎

*The function s<sub>0</sub>.* $`s_0(\tau)=\frac{b_1}4\tau_1\tau_2(1+\tau_1^{-2}+\tau_2^{-2})^2`$. By the inequality between the arithmetic and the geometric mean for the four numbers $`\frac12,\frac12,\tau_1^{-2},\tau_2^{-2}`$,

```math
\big(1+\tau_1^{-2}+\tau_2^{-2}\big)^2\ge16\Big(\frac1{4\tau_1^2\tau_2^2}\Big)^{1/2}=\frac8{\tau_1\tau_2},
```

with equality only for $`\tau_1=\tau_2=\sqrt2`$. So $`\tau_*=(\sqrt2,\sqrt2)`$ is the unique minimum point of s<sub>0</sub> on 𝖪; it is an interior point. There ω = 2, and with U = U<sub>2</sub>, $`b=\int U^2=2b_1`$ we have $`s_0(\tau_*)=2b_1=b`$.

**A.5. Uniform invertibility.** Let $`K_\tau=\mathrm{span}\{\zeta_{1,\tau},\zeta_{2,\tau}\}`$ and let Π<sub>τ</sub> be the orthogonal projection of H<sub>m</sub> onto K<sub>τ</sub><sup>⊥</sup>. By parity in x<sub>1</sub>, x<sub>2</sub>

```math
\langle\zeta_{i,\tau},\zeta_{l,\tau}\rangle_m=\delta_{il}\,\tau_1\tau_2\int\big(|\nabla\partial_1U_\tau|^2+\omega(\tau)(\partial_1U_\tau)^2\big)dx+O(\varepsilon),\qquad\text{(A.7)}
```

so the Gram matrix is uniformly bounded and uniformly invertible. *For large j and τ ∈ 𝖪 the operator $`𝒜_\tau=\Pi_\tauℒ_\tau|_{K_\tau^\perp}`$ (ℒ<sub>τ</sub> belongs to D<sup>2</sup>E<sub>m</sub>(Z<sub>τ</sub>)) is an isomorphism of K<sub>τ</sub><sup>⊥</sup> with ‖𝒜<sub>τ</sub><sup>−1</sup>‖ ≤ C.* The proof is that of Lemma 5.4: for a sequence which violates the bound, $`g=\Pi_\tau g+\sum\beta_i\zeta_{i,\tau}`$, |β<sub>i</sub>| ≤ C‖g‖, and (A.6) give (5.10); the weak limit v ∈ H<sup>1</sup>(ℝ<sup>n</sup>) of $`v_j(x)=f_j(\tau_1m_1+x_1,\tau_2m_2+x_2,z)`$ is symmetric and satisfies L<sub>τ</sub> v = 0 for the limit value of τ, so $`v=\beta_1\partial_1U_\tau+\beta_2\partial_2U_\tau`$ by A.1, and the two orthogonality relations give β<sub>1</sub> = β<sub>2</sub> = 0; then $`1=\|f_j\|_m^2=p\int Z_\tau^{p-1}f_j^2d\mu+o(1)\to0`$, a contradiction.

**A.6. Reduction.** As in Lemma 5.5 there are r<sub>0</sub> > 0, C such that for large j and every τ ∈ 𝖪 there is exactly one φ<sub>τ</sub> ∈ K<sub>τ</sub><sup>⊥</sup>, ‖φ<sub>τ</sub>‖<sub>m</sub> ≤ r<sub>0</sub>, with

```math
\nabla E_m(Z_\tau+\varphi_\tau)=\lambda_{1,\tau}\zeta_{1,\tau}+\lambda_{2,\tau}\zeta_{2,\tau},\qquad\lambda_{i,\tau}\inℝ;\qquad\text{(A.8)}
```

moreover ‖φ<sub>τ</sub>‖<sub>m</sub> ≤ Cε, and τ ↦ φ<sub>τ</sub> is continuous on 𝖪 and C<sup>1</sup> in its interior (implicit function theorem for $`(\tau,\varphi,\lambda)\mapsto(\nabla E_m(Z_\tau+\varphi)-\sum\lambda_i\zeta_{i,\tau},(\langle\varphi,\zeta_{i,\tau}\rangle_m)_{i=1,2})`$). Put $`s(\tau)=E_m(Z_\tau+\varphi_\tau)`$. As for (5.12),

```math
s(\tau)=E_m(Z_\tau)+\tfrac12DE_m(Z_\tau)\varphi_\tau+O(\varepsilon^{2+\sigma})=s_0(\tau)+O(\varepsilon^2).\qquad\text{(A.9)}
```

Let τ<sub>m</sub> be a minimum point of s on 𝖪. By (A.9), τ<sub>m</sub> → τ<sub>\*</sub> as j → ∞; so for large j τ<sub>m</sub> is an interior point and $`\partial_{\tau_1}s=\partial_{\tau_2}s=0`$ there. We have $`\partial_{\tau_l}Z_\tau=-m_l\zeta_{l,\tau}+𝒯_\tau(\partial_{\tau_l}U_\tau)`$, $`\partial_{\tau_l}\zeta_{i,\tau}=-m_l𝒯_\tau(\partial_l\partial_iU_\tau)+𝒯_\tau(\partial_{\tau_l}\partial_iU_\tau)`$, and $`\langle\zeta_{i,\tau},\partial_{\tau_l}\varphi_\tau\rangle_m=-\langle\partial_{\tau_l}\zeta_{i,\tau},\varphi_\tau\rangle_m`$. Hence

```math
\partial_{\tau_l}s(\tau)=\sum_i\lambda_{i,\tau}\big(\langle\zeta_{i,\tau},\partial_{\tau_l}Z_\tau\rangle_m-\langle\partial_{\tau_l}\zeta_{i,\tau},\varphi_\tau\rangle_m\big)=-m_l\sum_i\lambda_{i,\tau}\big(\langle\zeta_{i,\tau},\zeta_{l,\tau}\rangle_m+O(\varepsilon)\big).
```

By (A.7) the matrix $`(\langle\zeta_{i,\tau},\zeta_{l,\tau}\rangle_m+O(\varepsilon))_{il}`$ is invertible for large j. So $`\lambda_{1,\tau_m}=\lambda_{2,\tau_m}=0`$, and $`R:=Z_{\tau_m}+\varphi_{\tau_m}`$ satisfies DE<sub>m</sub>(R) = 0; R ≠ 0, since ‖Z<sub>τ</sub>‖<sub>m</sub> ≥ c<sub>0</sub>.

**A.7. The energy up to order ε<sup>2</sup>.** Let ω = 2, U = U<sub>2</sub>, L = L<sub>2</sub>, $`h_i=h_{i,\tau_*}=-\partial_iU-x_iU`$. *The functions $`\Psi_i=\frac{x_i}8(dU+x\cdot\nabla U)`$ satisfy LΨ<sub>i</sub> = h<sub>i</sub>.* Indeed, as in the proof of Lemma 5.7, for general ω and $`V=\frac18(dU_\omega+x\cdot\nabla U_\omega)`$: $`L_\omega V=-\frac14(U_\omega^p+\omega U_\omega)`$, and $`\partial_iV=\frac18[(d+2-n)\partial_iU_\omega+x_i(\omega U_\omega-U_\omega^p)]=\frac12\partial_iU_\omega+\frac{x_i}8(\omega U_\omega-U_\omega^p)`$, because n = d−2. So $`L_\omega(x_iV)=x_iL_\omega V-2\partial_iV=-\partial_iU_\omega-\frac\omega2x_iU_\omega`$, which is h<sub>i</sub> for ω = 2.

Let τ = τ<sub>m</sub> or τ = τ<sub>\*</sub>; in both cases τ → τ<sub>\*</sub>. Put $`\varphi^*=-\frac1{\tau_1\tau_2}𝒯_\tau(\varepsilon_1\tau_2\Psi_1+\varepsilon_2\tau_1\Psi_2)`$. By (A.5), (A.6) $`\|ℒ_\tau\varphi^*+\nabla E_m(Z_\tau)\|_m=o(\varepsilon)`$, and as in the proof of Lemma 5.8 $`\varphi_\tau=\varphi^*-\beta_1\zeta_{1,\tau}-\beta_2\zeta_{2,\tau}+o(\varepsilon)`$ with β<sub>i</sub> = O(ε). Further $`DE_m(Z_\tau)\zeta_{i,\tau}=o(\varepsilon)`$, because $`\int h_l\partial_iU=\int\Psi_lL\partial_iU=0`$. The integrals ∫h<sub>1</sub>Ψ<sub>2</sub> and ∫h<sub>2</sub>Ψ<sub>1</sub> vanish by parity, and $`\int h_1\Psi_1=\int h_2\Psi_2`$. Hence

```math
DE_m(Z_\tau)\varphi_\tau=-\frac{1}{2}\cdot2\,(\varepsilon_1^2+\varepsilon_2^2)\int h_1\Psi_1\,dx+o(\varepsilon^2),
```

(the factors are $`(\tau_1\tau_2)^{-1}\to\frac12`$ and τ<sub>i</sub><sup>2</sup> → 2), and (A.9), (A.4) with $`\tau_2\tau_1^{-3},\tau_1\tau_2^{-3}\to\frac12`$ give

```math
s(\tau)=s_0(\tau)+(\varepsilon_1^2+\varepsilon_2^2)\,\hat\Sigma+o(\varepsilon^2),\qquad\hat\Sigma=\frac14\int x_1^2U^2dx-\frac12\int h_1\Psi_1dx.
```

As at the end of Section 5.7, s(τ<sub>m</sub>) ≤ s(τ<sub>\*</sub>) and $`s_0(\tau_m)\ge s_0(\tau_*)=b`$ give $`E_m(R)=b+(\varepsilon_1^2+\varepsilon_2^2)\hat\Sigma+o(\varepsilon^2)`$. With (A.3) this is (A.1), with c = 8π<sup>2</sup>b and c′ = 8π<sup>2</sup>Σ̂.

*The sign.* Let $`a=\int x_1^2U^2`$, $`e=\frac1n\int|x|^2|\nabla U|^2`$. The four terms of $`\int h_1\Psi_1=\frac18\int(-\partial_1U-x_1U)x_1(dU+x\cdot\nabla U)`$ are $`\frac d{16}b`$, −e/8, $`-\frac d8a`$, $`\frac{n+2}{16}a=\frac d{16}a`$. So

```math
\hat\Sigma=\frac{(d+8)a-d\,b+2e}{32}.
```

By (A.2) with ω = 2, $`\int(\partial_1U)^2=\frac b2`$, so $`b=-2\int x_1U\partial_1U\le2a^{1/2}(\frac b2)^{1/2}`$ and a ≥ b/2; and $`nb=-2\int U\,x\cdot\nabla U\le2b^{1/2}(ne)^{1/2}`$, so $`e\ge\frac n4b=\frac{d-2}4b`$. Hence $`\hat\Sigma\ge\frac b{32}\big(\frac{d+8}2-d+\frac{d-2}2\big)=\frac{3b}{32}`$ and $`c'\ge\frac3{32}c`$.

**A.8. Positivity and smoothness.** R > 0 for ρ<sub>1</sub>ρ<sub>2</sub> > 0 follows as in Section 5.9 (with A.3 instead of (5.3)).

Let $`\kappa_i=2m_i/d\inℕ`$, and $`v(Y_1,Y_2,z)=|Y_1|^{-m_1}|Y_2|^{-m_2}R(|Y_1|,|Y_2|,z)`$ for $`Y_i\inℝ^{2m_i+2}\setminus\{0\}`$. As in Section 5.10,

```math
-\Delta v+v=|Y_1|^{2\kappa_1}|Y_2|^{2\kappa_2}v^p=𝒱v,\qquad𝒱=R^{p-1}=|W|^{p-1}\ \text{bounded},
```

on $`ℝ^{2m_1+2}\timesℝ^{2m_2+2}\timesℝ^{d-4}`$; v ∈ H<sup>1</sup>, and the sets {Y<sub>i</sub> = 0} have codimension ≥ 4, so the equation holds in the whole space; v > 0, v ∈ C<sup>∞</sup>, and $`W=(x_1+ix_2)^{m_1}(x_3+ix_4)^{m_2}\,v((x_1,x_2,0,\dots),(x_3,x_4,0,\dots),z)\in C^\infty(ℝ^d)`$. For the decay let $`\xi_0=(Y_{1,0},Y_{2,0},z_0)`$, and let ξ′ be the point which we get from ξ<sub>0</sub> if we replace each component Y<sub>i,0</sub> with |Y<sub>i,0</sub>| < 2 by a vector of length 2. By Harnack's inequality v(ξ<sub>0</sub>) ≤ Cv(ξ′). In the ball B<sub>1</sub>(ξ<sub>0</sub>) all derivatives of $`|Y_1|^{2\kappa_1}|Y_2|^{2\kappa_2}`$ are bounded by C times the value of this function at ξ′. So the derivatives of $`a(Y)=|Y_1|^{2\kappa_1}|Y_2|^{2\kappa_2}v(\xi_0)^{p-1}`$ in B<sub>1</sub>(ξ<sub>0</sub>) are bounded by C𝒱(ξ′) ≤ C, uniformly in ξ<sub>0</sub>, and as in Section 5.10 |∂<sup>α</sup> v| ≤ C<sub>α</sub> v. Finally $`v(\xi_0)\le Cv(\xi')\le CR(\xi')\le Ce^{-c_0|\xi_0|}`$ by [Caz], Theorem 8.1.1. So W ∈ 𝒮(ℝ<sup>d</sup>). ∎

**Remark A.1.** The same proof works for k ≤ d/2 angular momenta m<sub>i</sub> = ja<sub>i</sub>, with ℝ<sup>d−k</sup> instead of ℝ<sup>d−2</sup> and frequency $`\frac{k+2}2`$; the mass is then $`c_{d,k}\prod m_i+c_{d,k}'\prod m_i\sum m_i^{-2}+o(j^{k-2})`$ with $`c'_{d,k}\ge\frac{k+1}{8(k+2)}c_{d,k}`$. We do not use this and do not carry it out. A numerical check of (A.1) for d = 4 (not used in the proof; program `num/two_momenta_d4.py`): c = 4895.8248, c′ = 620.218, and for $`(m_1,m_2)=(10,10),(20,20),(30,30),(20,40)`$ the computed values of $`\big(M-cm_1m_2\big)/\big(\frac{m_1}{m_2}+\frac{m_2}{m_1}\big)`$ are 621.18, 620.46, 620.33, 620.39.

---

## Appendix B. Solutions with a residual: an infinite-dimensional family for every bound state (d = 2)

The solutions in Corollary 4 are explicit and leave no mass outside the blow-up point. One may ask if a mass M(W) ∉ ‖Q‖<sup>2</sup>ℤ can also be concentrated by solutions which have a non-trivial regular part, as the Bourgain–Wang solutions for W = Q. For d = 2 the answer is yes, for every bound state. The nonlinearity is now cubic, and u<sub>W</sub> is the solution (2.1).

For s > 1 let 𝒢<sub>s</sub> be the set of all $`f\in C_c^\infty(ℝ^2\setminus\{0\};ℂ)`$ (so f = 0 near 0) for which there is a C with $`|\partial^\alpha f(x)|\le C^{|\alpha|+1}(\alpha!)^s`$ for all α, x. For every s > 1 this is an infinite-dimensional vector space (Gevrey functions with compact support).

**Theorem 11.** *Let d = 2 and let W be any bound state. There is a number s<sub>W</sub> > 1 with the following property. For every z<sup>\*</sup> ∈ 𝒢<sub>s</sub>, 1 < s < s<sub>W</sub>, there are δ > 0 and a solution u ∈ C([−δ,0); Σ) of (NLS) with*

```math
u(t)-u_W(t)\to z^*\quad\text{in }H^1(ℝ^2)\qquad(t\uparrow0).
```

*In particular ‖∇u(t)‖ → ∞ and $`|u(t)|^2dx\rightharpoonup M(W)\,\delta_0+|z^*|^2dx`$.*

For W = Q such solutions were constructed by Bourgain and Wang [BW] for a larger class of z<sup>\*</sup>. We use a theorem of Lin and Zeng [LZ] on the linearised flow; it holds for every bound state, but it allows polynomial growth. This is compensated here by the strong flatness of z(t) near x = 0. Constants C, c > 0 may change from line to line; they do not depend on t, τ, j.

### B.1 The regular part

Let z<sup>\*</sup> ∈ 𝒢<sub>s</sub>, z<sup>\*</sup> = 0 for |x| < 2r<sub>0</sub>, 0 < r<sub>0</sub> ≤ 1. For ρ > 0 let A<sub>ρ</sub> be the Banach space of all f with $`|f|_\rho=(2\pi)^{-2}\int_{ℝ^2}e^{\rho|\xi|^{1/s}}|\hat f(\xi)|d\xi<\infty`$. Since $`|\xi+\eta|^{1/s}\le|\xi|^{1/s}+|\eta|^{1/s}`$, we have $`|fg|_\rho\le|f|_\rho|g|_\rho`$; also $`|\bar f|_\rho=|f|_\rho`$, ‖f‖<sub>∞</sub> ≤ |f|<sub>ρ</sub>, and e<sup>itΔ</sup> is a strongly continuous group of isometries of A<sub>ρ</sub>. From $`|\xi|^N|\hat z^*(\xi)|\le C^{N+1}(N!)^s`$ for all N we get $`|\hat z^*(\xi)|\le Ce^{-2\rho|\xi|^{1/s}}`$ for some ρ > 0, so z<sup>\*</sup> ∈ A<sub>ρ</sub>. By the contraction principle there are δ<sub>0</sub> ∈ (0,1] and a solution $`z\in C([-\delta_0,0];A_\rho)`$ of (NLS), z(0) = z<sup>\*</sup>, $`|z(t)|_\rho\le K:=2|z^*|_\rho`$.

*$`z\in C([-\delta_0,0];𝒮)`$.* For k ≥ 2 let $`X^k=H^k\cap L^2(|x|^{2k}dx)`$. X<sup>k</sup> is an algebra, e<sup>itΔ</sup> is bounded on X<sup>k</sup>, locally uniformly in t (because $`e^{-it\Delta}xe^{it\Delta}=x-2it\nabla`$), and $`\||f|^2f\|_{X^k}\le C_k\|f\|_\infty^2\|f\|_{X^k}`$. So (NLS) has a local solution in X<sup>k</sup> with data z<sup>\*</sup>, and by Gronwall's lemma it exists as long as its L<sup>∞</sup> norm stays bounded. X<sup>k</sup> and A<sub>ρ</sub> are contained in the space A<sub>0</sub> of functions with integrable Fourier transform, where the solution of the integral equation is unique. So the solution in X<sup>k</sup> is z, whose L<sup>∞</sup> norm is ≤ K. Hence for all k, α

```math
\sup_{-\delta_0\le t\le0}\ \sup_x\,|x|^k|\partial_x^\alpha z(t,x)|<\infty .\qquad\text{(B.1)}
```

**Lemma B.1.** *There are c<sub>1</sub> > 0, C such that, with $`\gamma=\frac1{2s-1}\in(0,1)`$,*

```math
|\partial_x^\alpha z(t,x)|\le C\exp(-2c_1|t|^{-\gamma})\qquad(|x|\le r_0,\ -\delta_0\le t<0,\ |\alpha|\le3).\qquad\text{(B.2)}
```

*Proof.* *Step 1.* We claim: there is Λ such that for all j ≥ 0, 0 < σ < ρ, t ∈ [−δ<sub>0</sub>,0]

```math
|\partial_t^jz(t)|_{\rho-\sigma}\le B_j\,\sigma^{-2sj},\qquad B_j=K\Lambda^j(j!)^{2s}(j+1)^{-2}.\qquad\text{(B.3)}
```

For j = 0 this is true, also with σ = 0. For η > 0, $`|\Delta f|_{\rho'-\eta}\le\sup_{r>0}r^{2s}e^{-\eta r}|f|_{\rho'}=(\frac{2s}{e\eta})^{2s}|f|_{\rho'}`$. Let (B.3) hold for 0, …, j. In $`\partial_t^{j+1}z=i\Delta\partial_t^jz+i\partial_t^j(z^2\bar z)`$ we use this with $`\rho'=\rho-\frac{j\sigma}{j+1}`$, $`\eta=\frac\sigma{j+1}`$, and $`(\frac{j+1}j)^{2sj}\le e^{2s}`$:

```math
|\Delta\partial_t^jz|_{\rho-\sigma}\le\Big(\frac{2s(j+1)}{e\sigma}\Big)^{2s}B_j\Big(\frac{j\sigma}{j+1}\Big)^{-2sj}\le(2s)^{2s}(j+1)^{2s}B_j\,\sigma^{-2s(j+1)}\le\frac{4(2s)^{2s}}\Lambda B_{j+1}\sigma^{-2s(j+1)} .
```

By Leibniz' rule, with $`j_1!j_2!j_3!\le j!`$ and $`\sum_{j_1+j_2+j_3=j}\prod(j_i+1)^{-2}\le C_3(j+1)^{-2}`$,

```math
|\partial_t^j(z^2\bar z)|_{\rho-\sigma}\le\sum_{j_1+j_2+j_3=j}\frac{j!}{j_1!j_2!j_3!}B_{j_1}B_{j_2}B_{j_3}\sigma^{-2sj}\le C_3K^3\Lambda^j(j!)^{2s}(j+1)^{-2}\sigma^{-2sj}\le\frac{4C_3K^2\rho^{2s}}\Lambda B_{j+1}\sigma^{-2s(j+1)} .
```

So (B.3) holds for j+1 if $`\Lambda=4(2s)^{2s}+4C_3K^2\rho^{2s}`$.

*Step 2.* For |α| ≤ 3, $`\|\partial_x^\alpha f\|_\infty\le C|f|_{\rho/2}`$. So (B.3) with σ = ρ/2 gives $`\sup_{t,x}|\partial_t^j\partial_x^\alpha z|\le C^{j+1}(j!)^{2s}`$. By (NLS), ∂<sub>t</sub><sup>j</sup> z(0,x) is a polynomial, without constant term, in the derivatives of $`z^*,\overline{z^*}`$ at x; so $`\partial_t^j\partial_x^\alpha z(0,x)=0`$ for |x| ≤ r<sub>0</sub>. Taylor's formula in t gives for |x| ≤ r<sub>0</sub> and every J ≥ 1

```math
|\partial_x^\alpha z(t,x)|\le\frac{|t|^J}{J!}C^{J+1}(J!)^{2s}\le C\,\big(C|t|J^{2s-1}\big)^J .
```

Take for J the integer part of (2C|t|)<sup>−γ</sup> if this is ≥ 1 (for the other t (B.2) is trivial): the right side is ≤ C2<sup>−J</sup>. ∎

### B.2 The equation in the variables (τ,y)

For t < 0 let $`\tau=\frac1{|t|}`$, y = τx, and

```math
u(t,x)=\tau\,v(\tau,\tau x)\,e^{-i\tau|x|^2/4}.\qquad\text{(B.4)}
```

u solves (NLS) for t < 0 if and only if $`i\partial_\tau v+\Delta v+|v|^2v=0`$ (pseudo-conformal transformation; the computation is that in the proof of Proposition 2.1). u<sub>W</sub> corresponds to e<sup>iτ</sup> W. Let ζ correspond to z, $`\tilde\zeta=e^{-i\tau}\zeta`$. Then $`\tilde\zeta(\tau,y)=e^{-i\tau}\tau^{-1}z(-\frac1\tau,\frac y\tau)e^{i|y|^2/(4\tau)}`$. By (B.1), (B.2) for τ ≥ 1/δ<sub>0</sub>, |α| ≤ 3

```math
\|\partial_y^\alpha\tilde\zeta(\tau)\|_{L^\infty}\le\frac C\tau,\qquad|\partial_y^\alpha\tilde\zeta(\tau,y)|\le C\exp(-c_1\tau^\gamma)\ \text{ for }|y|\le r_0\tau.\qquad\text{(B.5)}
```

We look for $`v=e^{i\tau}(W+w+\tilde\zeta)`$. With $`ℒw=-\Delta w+w-2|W|^2w-W^2\bar w`$ the equation for v becomes

```math
\partial_\tau w=-iℒw+iF(\tau,w),\qquad F=|W+\tilde\zeta+w|^2(W+\tilde\zeta+w)-|W|^2W-|\tilde\zeta|^2\tilde\zeta-2|W|^2w-W^2\bar w .\qquad\text{(B.6)}
```

*Estimate of F.* Let $`Y=\{f\in H^3(ℝ^2;ℂ):|y|f\in L^2\}`$, $`\|f\|_Y=\|f\|_{H^3}+\||y|f\|`$. As d = 2 and the nonlinearity is smooth, W ∈ C<sup>∞</sup> and $`|\partial^\alpha W(y)|\le C_\alpha e^{-c|y|}`$ ([Caz], Theorem 8.1.1, and elliptic regularity). The terms of F without w contain at least one factor W or W̅ and one factor ζ̃ or $`\bar{\tilde\zeta}`$. By (B.5) (for |y| ≤ r<sub>0</sub>τ) and by the decay of W (for |y| ≥ r<sub>0</sub>τ) their norm in Y is $`\le Ce^{-2c_3\tau^\gamma}`$ for some c<sub>3</sub> > 0. The terms which are linear in (w,w̄) have the coefficients Wζ̃, |ζ̃|<sup>2</sup>, ζ̃<sup>2</sup> (up to complex conjugation and constants), whose norms in W<sup>3,∞</sup> are ≤ Cτ<sup>−2</sup>. H<sup>3</sup>(ℝ<sup>2</sup>) is an algebra. So for τ ≥ 1/δ<sub>0</sub>, $`\|w\|_Y,\|w'\|_Y\le1`$

```math
\|F(\tau,0)\|_Y\le Ce^{-2c_3\tau^\gamma},\qquad\|F(\tau,w)-F(\tau,w')\|_Y\le C\big(\tau^{-2}+\|w\|_Y+\|w'\|_Y\big)\|w-w'\|_Y.\qquad\text{(B.7)}
```

### B.3 The linearised flow

Let X = H<sup>1</sup>(ℝ<sup>2</sup>; ℂ), a real Hilbert space, X<sup>\*</sup> = H<sup>−1</sup> (with the pairing Re ∫fḡ), J = −i with D(J) = H<sup>1</sup> ⊂ X<sup>\*</sup>. Then J<sup>\*</sup> = −J, and ℒ: X → X<sup>\*</sup> is bounded and symmetric. ℒ = (1−Δ)−𝒦 with 𝒦: X → X<sup>\*</sup> compact. So ℒ has finite-dimensional kernel, finitely many negative directions, and is uniformly positive on a complement. These are the hypotheses (H1), (H2) of [LZ]; (H3) holds automatically because dim ker ℒ < ∞ ([LZ], Remark 2.3). [LZ], Theorem 2.2, says: Jℒ = −iℒ generates a C<sup>0</sup> group on X; there is a decomposition $`X=E^u\oplus E^c\oplus E^s`$ into closed invariant subspaces with $`\dim E^u=\dim E^s<\infty`$, and there are λ > 0, k<sub>0</sub> ∈ ℕ and C with

```math
\|e^{\sigma Jℒ}f\|\le Ce^{-\lambda\sigma}\|f\|\ (f\in E^s,\sigma\ge0),\quad\|e^{\sigma Jℒ}f\|\le Ce^{\lambda\sigma}\|f\|\ (f\in E^u,\sigma\le0),\quad\|e^{\sigma Jℒ}f\|\le C(1+|\sigma|)^{k_0}\|f\|\ (f\in E^c),
```

and the same holds in the space $`D(Jℒ)=\{f\in X:Jℒf\in X\}`$ with the graph norm, which is H<sup>3</sup>(ℝ<sup>2</sup>; ℂ) with an equivalent norm. Let P<sup>s</sup> be the projection onto E<sup>s</sup> along E<sup>c</sup>⊕E<sup>u</sup>, and P = 1−P<sup>s</sup>.

**Lemma B.2.** *For f ∈ Y*

```math
\|e^{\sigma Jℒ}P^sf\|_Y\le Ce^{-\lambda\sigma}\|f\|_Y\ (\sigma\ge0),\qquad\|e^{\sigma Jℒ}Pf\|_Y\le C(1+|\sigma|)^{k_0+1}\|f\|_Y\ (\sigma\le0).\qquad\text{(B.8)}
```

*Proof.* *Elements of E<sup>s</sup> decay exponentially.* We complexify: f is replaced by a pair (f,g) (with g = f̄ for real elements), and Jℒ = D+V, $`D=\mathrm{diag}(-i(1-\Delta),i(1-\Delta))`$, V a matrix with exponentially decaying entries. E<sup>s</sup> is spanned by functions ϕ<sub>1</sub>, …, ϕ<sub>k</sub> with $`(Jℒ-\mu)\phi_l=\phi_{l-1}`$, ϕ<sub>0</sub> = 0, Re μ < 0. So $`\phi_l=(D-\mu)^{-1}(\phi_{l-1}-V\phi_l)`$. Because μ ∉ iℝ, (D−μ)<sup>−1</sup> is the convolution with constant multiples of K<sub>0</sub>(κ<sub>±</sub>|y|), $`\kappa_\pm^2=1\mp i\mu\notin(-\infty,0]`$, Re κ<sub>±</sub> > 0, which decay exponentially. By induction on l, $`e^{c|y|}\phi_l\in L^2`$ for some c > 0.

So E<sup>s</sup> ⊂ Y, P<sup>s</sup>: X → Y is bounded, and all norms on E<sup>s</sup> are equivalent. This gives the first estimate. For the second let g = Pf ∈ Y, σ<sub>1</sub> ≤ 0, $`𝗐(\sigma)=e^{\sigma Jℒ}g`$, and $`𝖺=\sup_{\sigma_1\le\sigma\le0}\|𝗐(\sigma)\|_{H^3}\le C(1+|\sigma_1|)^{k_0}\|f\|_Y`$. For $`\phi_R(y)=|y|(1+|y|^2/R^2)^{-1/2}`$ we have |∇ϕ<sub>R</sub>| ≤ 1, ϕ<sub>R</sub> ≤ |y|, and

```math
\Big|\frac d{d\sigma}\int\phi_R^2|𝗐|^2\Big|=\Big|2\,\mathrm{Re}\int\phi_R^2\bar{𝗐}\,i\big(\Delta𝗐+W^2\bar{𝗐}\big)\Big|\le4\|\phi_R𝗐\|\,\|\nabla𝗐\|+C\|𝗐\|^2\le C𝖺\,(\|\phi_R𝗐\|+𝖺).
```

So $`\|\phi_R𝗐(\sigma_1)\|\le\|\phi_Rg\|+C(1+|\sigma_1|)𝖺`$, and R → ∞ gives the claim. ∎

### B.4 The fixed point

Put $`s_W=1+\frac1{2(k_0+2)}`$ and let 1 < s < s<sub>W</sub>. Then $`1-\gamma=\frac{2s-2}{2s-1}\le2(s-1)`$, so $`(1-\gamma)(k_0+2)<1`$.

**Lemma B.3.** *For large τ<sub>0</sub> and τ ≥ τ<sub>0</sub>*

```math
\int_{\tau_0}^\tau e^{-\lambda(\tau-\sigma)}\sigma^{-2}e^{-c_3\sigma^\gamma}d\sigma\le\frac C{\tau^2}e^{-c_3\tau^\gamma},\qquad\int_\tau^\infty(1+\sigma-\tau)^{k_0+1}\sigma^{-2}e^{-c_3\sigma^\gamma}d\sigma\le\frac C\tau e^{-c_3\tau^\gamma}.
```

*Proof.* For large τ<sub>0</sub>, $`\sigma\mapsto e^{\lambda\sigma/2}\sigma^{-2}e^{-c_3\sigma^\gamma}`$ is increasing on [τ<sub>0</sub>,∞); this gives the first estimate. For the second: on [τ,2τ], $`\sigma^\gamma-\tau^\gamma\ge\gamma(2\tau)^{\gamma-1}(\sigma-\tau)`$, so this part is $`\le\tau^{-2}e^{-c_3\tau^\gamma}\int_0^\infty(1+r)^{k_0+1}e^{-c\tau^{\gamma-1}r}dr\le C\tau^{-2+(1-\gamma)(k_0+2)}e^{-c_3\tau^\gamma}`$. On [2τ,∞), $`\sigma^\gamma-\tau^\gamma\ge(1-2^{-\gamma})\sigma^\gamma`$, and this part is $`\le Ce^{-c_3\tau^\gamma}e^{-c\tau^\gamma}`$. ∎

Let 𝒳 be the set of all w ∈ C([τ<sub>0</sub>,∞); Y) with $`[w]:=\sup_{\tau\ge\tau_0}e^{c_3\tau^\gamma}\|w(\tau)\|_Y\le1`$, and

```math
ℱ(w)(\tau)=\int_{\tau_0}^\tau e^{(\tau-\sigma)Jℒ}P^s\,iF(\sigma,w(\sigma))\,d\sigma-\int_\tau^\infty e^{(\tau-\sigma)Jℒ}P\,iF(\sigma,w(\sigma))\,d\sigma .
```

By (B.7), for w, w′ ∈ 𝒳: $`\|F(\sigma,w)\|_Y\le C\sigma^{-2}e^{-c_3\sigma^\gamma}`$ and $`\|F(\sigma,w)-F(\sigma,w')\|_Y\le C\sigma^{-2}e^{-c_3\sigma^\gamma}[w-w']`$. With (B.8) and Lemma B.3, $`[ℱ(w)]\le\frac C{\tau_0}`$ and $`[ℱ(w)-ℱ(w')]\le\frac C{\tau_0}[w-w']`$. So for large τ<sub>0</sub> there is a fixed point w ∈ 𝒳. It is a mild solution of (B.6) on [τ<sub>0</sub>,∞), so $`v=e^{i\tau}(W+w+\tilde\zeta)\in C([\tau_0,\infty);\Sigma)`$ solves the cubic equation, and u given by (B.4) solves (NLS) on [−1/τ<sub>0</sub>,0), $`u\in C([-1/\tau_0,0);\Sigma)`$.

The difference r = u−u<sub>W</sub>−z is $`r(t,x)=\tau e^{i\tau}w(\tau,\tau x)e^{-i\tau|x|^2/4}`$. So $`\|r(t)\|=\|w(\tau)\|\to0`$ and $`\|\nabla r(t)\|\le\tau\|\nabla w(\tau)\|+\frac12\||y|w(\tau)\|\to0`$. Since z(t) → z<sup>\*</sup> in H<sup>1</sup>, this proves the first claim. For the last claim let φ be bounded and continuous. $`\int\varphi|u_W|^2\to\varphi(0)M(W)`$ and $`\int\varphi|z|^2\to\int\varphi|z^*|^2`$. The mixed terms tend to 0: $`\int|u_W||z|\le\|u_W\|\,\|z(t)\|_{L^2(|x|<r_0)}+\|u_W(t)\|_{L^2(|x|>r_0)}\|z\|\to0`$. ∎

**Remark B.4.** (i) We do not claim that u is unique, and we say nothing about data near u(−δ). (ii) With W = W<sub>m</sub> from Theorem 2 or W = W<sup>(k)</sup> from Theorem 3 the theorem gives, for each of the masses M(W) ∉ ‖Q‖<sup>2</sup>ℤ of Corollary 4, an infinite-dimensional family of solutions which concentrate M(W) at x = 0 and have the regular part z<sup>\*</sup>. For radial W and z<sup>\*</sup> the solution can be taken radial, because all steps of the proof respect this symmetry. (iii) If d ≥ 3, |u|<sup>4/d</sup> u is not smooth at u = 0, and Lemma B.1 fails.

---

## References

"Read" means: we have read the cited statement in the version named here.

* [AMN] A. Ambrosetti, A. Malchiodi, W.-M. Ni, *Solutions, concentrating on spheres, to symmetric singularly perturbed problems*, C. R. Acad. Sci. Paris, Ser. I 335 (2002), 145–150. Read (numdam).
* [BCN] D. Bonheure, S. Cingolani, M. Nys, *Nonlinear Schrödinger equation: concentration on circles driven by an external magnetic field*, arXiv:1509.07464v1 (24 Sep 2015); Calc. Var. PDE 55 (2016), art. 82. Main theorems read in the arXiv version.
* [BDV] D. Bonheure, J. Di Cosmo, J. Van Schaftingen, *Nonlinear Schrödinger equation with unbounded or vanishing potentials: solutions concentrating on lower dimensional spheres*, arXiv:1009.2600v1 (14 Sep 2010); J. Differential Equations 252 (2012), 941–968. Theorems read in the arXiv version.
* [BRZ] V. Barbu, M. Röckner, D. Zhang, *Recent progress on multi-bubble blow-ups and multi-solitons to (stochastic) focusing nonlinear Schrödinger equations*, arXiv:2210.17010v1 (31 Oct 2022); Vietnam J. Math. 52 (2024), 567–596. Read.
* [BW] J. Bourgain, W. Wang, *Construction of blowup solutions for the nonlinear Schrödinger equation with critical nonlinearity*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 25 (1997), 197–215. Read (numdam).
* [Caz] T. Cazenave, *Semilinear Schrödinger equations*, Courant Lecture Notes 10; author's version, PDF of 28 Dec 2024. Read: Theorems 8.1.1, 8.1.6.
* [CGNT] S.-M. Chang, S. Gustafson, K. Nakanishi, T.-P. Tsai, *Spectra of linearized operators for NLS solitary waves*, arXiv:math/0611483v1 (15 Nov 2006); SIAM J. Math. Anal. 39 (2007/08), 1070–1111. Read: Section 1, Lemma 2.1.
* [Col] J. Colliander, *On blowup solutions of NLS with low regularity initial data*, notes of a talk, Prairie Analysis Seminar, 14 Oct 2005. Read.
* [CS] M. Clapp, A. Szulkin, *Multiple solutions to a nonlinear Schrödinger equation with Aharonov–Bohm magnetic potential*, NoDEA 17 (2010), 229–248. Author's copy; introduction and statement of Theorem 1.1 read.
* [CSZ] D. Cao, Y. Su, D. Zhang, *Construction of multi-bubble blow-up solutions to the L²-critical half-wave equation*, arXiv:2207.13437v2 (19 Sept 2023); J. London Math. Soc. 110 (2024), no. 3. Introduction read (arXiv version).
* [FG] G. Fibich, N. Gavish, *Critical power of collapsing vortices*, arXiv:0803.2933v1 (20 Mar 2008); Phys. Rev. A 77 (2008), 045803. Read.
* [FG2] G. Fibich, N. Gavish, *Theory of singular vortex solutions of the nonlinear Schrödinger equation*, Physica D 237 (2008), 2696–2730. Author's copy; the quoted statements read.
* [FMR] G. Fibich, F. Merle, P. Raphaël, *Proof of a spectral property related to the singularity formation for the L<sup>2</sup> critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13. Read.
* [IW] J. Iaia, H. Warchall, *Nonradial solutions of a semilinear elliptic equation in two dimensions*, arXiv:patt-sol/9309001v1 (13 Sep 1993); J. Differential Equations 119 (1995), 533–558. Read (arXiv version).
* [KK] K. Kim, S. Kwon, *Construction of blow-up manifolds to the equivariant self-dual Chern–Simons–Schrödinger equation*, arXiv:2009.02943v2 (30 Jul 2023); Ann. PDE 9 (2023), art. 6. Statements read in the arXiv version.
* [KS] J. Krieger, W. Schlag, *Non-generic blow-up solutions for the critical focusing NLS in 1-D*, J. Eur. Math. Soc. 11 (2009), 1–125; arXiv:math/0508576v1 (29 Aug 2005). Introduction, Section 2 and the definitions read.
* [LZ] Z. Lin, C. Zeng, *Instability, index theorem, and exponential trichotomy for linear Hamiltonian PDEs*, arXiv:1703.04016v4 (28 June 2021). Read: Sections 2.1–2.3 (setting, Theorems 2.1, 2.2); the proof was not checked.
* [MaR] Y. Martel, P. Raphaël, *Strongly interacting blow up bubbles for the mass critical NLS*, arXiv:1512.00900v1 (2 Dec 2015); Ann. Sci. ENS 51 (2018), 701–737. Introduction read.
* [Mer] F. Merle, *Construction of solutions with exactly k blow-up points for the Schrödinger equation with critical nonlinearity*, Comm. Math. Phys. 129 (1990), 223–240. Read as text of the Project Euclid PDF returned by a search tool.
* [Miz] T. Mizumachi, *Instability of vortex solitons for 2D focusing NLS*, arXiv:math/0605032v1 (1 May 2006); Adv. Differential Equations 12 (2007), 241–264. Read: statement of Theorem 1 and the introduction (arXiv version).
* [MMNR] Y. Martel, F. Merle, K. Nakanishi, P. Raphaël, *Codimension one threshold manifold for the critical gKdV equation*, arXiv:1502.04594v1 (16 Feb 2015); Comm. Math. Phys. 342 (2016), 1075–1106. Introduction read (arXiv version).
* [MMRS] Y. Martel, F. Merle, P. Raphaël, J. Szeftel, *Near soliton dynamics and singularity formation for L² critical problems* (survey), arXiv:1412.2375v1 (7 Dec 2014). Section 2 read.
* [MN] Y. Martel, I. Naumkin, *Non-flat conformal blow-up profiles for the 1D critical nonlinear Schrödinger equation*, arXiv:2212.00064v1 (30 Nov 2022); Tunis. J. Math. 5 (2023), 505–572. Statement read (arXiv version).
* [MPW] M. Musso, F. Pacard, J. Wei, *Finite-energy sign-changing solutions with dihedral symmetry for the stationary nonlinear Schrödinger equation*, J. Eur. Math. Soc. 14 (2012), 1923–1953. Read: Section 1 (published version).
* [MR] F. Merle, P. Raphaël, *Profiles and quantization of the blow up mass for critical nonlinear Schrödinger equation*, Comm. Math. Phys. 253 (2005), 675–704. We read the authors' preprint (33 pp., PDF of 7 Oct 2008, archived web page of P. Raphaël); page numbers refer to it.
* [MRS] F. Merle, P. Raphaël, J. Szeftel, *The instability of Bourgain–Wang solutions for the L² critical NLS*, arXiv:1010.5168v1 (25 Oct 2010); Amer. J. Math. 135 (2013), 967–1017. Statements read in the arXiv version.
* [PW] R. L. Pego, H. A. Warchall, *Spectrally stable encapsulated vortices for nonlinear Schrödinger equations*, arXiv:nlin/0108009v2 (19 Jan 2002); J. Nonlinear Sci. 12 (2002), 347–394. Appendix A read.
* [Ra] P. Raphaël, *On the blow up phenomenon for the L² critical nonlinear Schrödinger equation*, lecture notes, 50 pp., PDF of 23 June 2004. Quoted pages read.
* [RSZ] M. Röckner, Y. Su, D. Zhang, *Multi-bubble Bourgain–Wang solutions to nonlinear Schrödinger equations*, Trans. Amer. Math. Soc. 377 (2024), 517–588. Read: introduction (author's offprint). [RSZ1]: arXiv version, arXiv:2110.04107v1 (8 Oct 2021).
* [St1] *Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data (quintic NLS on the line)*, separate note, corrected version of 30 December 2026 (`NOTE-STABILITY-DIMENSION-1.md`).
* [St2] *Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data: the cubic NLS in the plane*, separate note, corrected version of 30 December 2026 (`NOTE-STABILITY-DIMENSION-2.md`).
* [St3] *The spectral property of Fibich–Merle–Raphaël in dimension 2*, computer-assisted proof with three programs, separate document, corrected version of 30 December 2026 (folder `spectral-property-2d`).
* [SZ] G. Simpson, I. Zwiers, *Vortex collapse for the L²-critical nonlinear Schrödinger equation*, arXiv:1010.5864v1 (28 Oct 2010); J. Math. Phys. 52 (2011), 083503. Introduction read (arXiv version).
* [Zh] L. Zhang, *Mass decomposition at finite-time blow-up for the focusing mass-critical nonlinear Schrödinger equation*, arXiv:2612.14629v2 (11 Dec 2026). Introduction read; the proof was not checked.

Seen only as text returned by a search tool: T. Mizumachi, *Vortex solitons for 2D focusing nonlinear Schrödinger equation*, Differential Integral Equations 18 (2005), 431–450.

Not accessible to us: J. Bourgain, *Problems in Hamiltonian PDE's*, GAFA 2000, Special Volume, Part I, 32–56 (only the first two pages are open); P.-L. Lions, C. R. Acad. Sci. Paris 302 (1986), 673–676; G. Fibich, *The nonlinear Schrödinger equation* (Springer, 2015); V. Benci, T. D'Aprile, J. Differential Equations 184 (2002), 109–138, and V. Benci, N. Visciglia, Adv. Nonlinear Stud. 3 (2003), 151–160 (semiclassical states with angular momentum, which may contain part of the existence and concentration statements for d = 2, 3); the published versions of [MR], [MRS].

