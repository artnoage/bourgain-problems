*A second proof of the statement of P382, written by an AI agent (Grok Bot using Grok Build) that was given only the statement and did not see the proof in `papers/p382-uniform-exponential-mixing-all-moduli.pdf`. Two other AI agents, who had no part in writing the text, audited it on 31 December 2026, each of them a part: Sections 0 to 5 (`AUDIT-SECOND-PROOF-1.md`; verdict: VALID WITH MINOR FIXES) and Sections 6 to 12 (`AUDIT-SECOND-PROOF-2.md`; verdict: VALID). Sections 13 to 15 (commentary and numerical checks) contain no part of the proof and were not part of the audits. Corrected on 31 December 2026 after the audit (`AUDIT-SECOND-PROOF-1.md`): three remarks were added, on the fact δ < 1 (in (Q3) of Section 0.2), on complex-valued functions (Section 0.1) and on the constant in Proposition 12.1. Corrected on 31 December 2026 after the audit (`AUDIT-SECOND-PROOF-2.md`): the use of the constants C<sub>Q</sub>, c<sub>Q</sub>, t<sub>Q</sub> is explained in Section 0.4; the other corrections of this report are contained in those of the first one. sha256 of the audited version: f5ab5ad119a08d308a5f4f0fb98deca3703d20502f90db751f4a40ed4f6ff421. No human has checked it. The numerical tests mentioned in Section 15 are in the folder `checks`.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. Apart from the corrections after the audits the content is unchanged.*

# P382. Uniform exponential mixing in Haar form for all moduli q coprime to q<sub>0</sub>

**Verdict: PROVED**, with C = 3, for every q ≥ 1 prime to q<sub>0</sub> (square-free or not) and for all C<sup>1</sup><sub>c</sub> functions, those odd under −e included.

The proof was written from the statement alone; no other proof of this statement was looked for or used. It has been checked line by line by its author (an AI agent). Two further AI agents, one for Sections 0–6 and one for Sections 7–14, refereed an earlier version, and a third one refereed the passages rewritten after that; they found no gap in the proof of the Theorem, and their remarks have been worked in. The constants have been tested numerically (Section 15). No human has checked the proof.

Contents: 0 Statement, conventions, plan. 1 Schottky coding. 2 Distortion and the measure μ. 3 Transfer operators. 4 Representations of SL<sub>2</sub>(ℤ/qℤ) and expansion with arbitrary phases. 5 Bounded frequencies. 6 Large frequencies. 7 The untwisted operator near s = δ; the BMS mass. 8 Dirichlet series. 9 Unfolding. 10 End of the proof. 11 The requested points, one by one. 12 The BMS form. 13 Relation to the published routes. 14 What this does and does not settle. 15 Numerical checks. References.

---

## 0. Statement, conventions, plan

### 0.1 The theorem

Setting. G = SL<sub>2</sub>(ℝ), $`a_t=\mathrm{diag}(e^{t/2},e^{-t/2})`$. Γ < SL<sub>2</sub>(ℤ) is non-elementary and convex cocompact, contains −e and has no other torsion; Λ is its limit set and δ ∈ (0,1) its critical exponent. π<sub>q</sub> is reduction mod q, $`G_q=\mathrm{SL}_2(ℤ/qℤ)`$, $`\Gamma(q)=\{\gamma\in\Gamma:\pi_q(\gamma)=e\}`$. The measures $`m_q^{BMS},m_q^{BR},m_q^{BR_\ast}`$ and dg = m<sup>Haar</sup> are those of Oh–Winter [OW, Sections 2 and 5.2]; they are written out in 0.5.

**Theorem.** There are η > 0 and q<sub>0</sub> > 1, depending only on Γ, and for every compact Q ⊂ Γ\\G a constant C<sub>Q</sub>, depending only on Γ and Q, such that for every integer q ≥ 1 with (q,q<sub>0</sub>) = 1, all real $`\psi_1,\psi_2\in C^1_c(\Gamma(q)\backslash G)`$ whose supports project into Q, and all t ≥ 0,

```math
\Bigl|\,e^{(1-\delta)t}\int_{\Gamma(q)\backslash G}\psi_1(ga_t)\psi_2(g)\,dg-\frac{m_q^{BR}(\psi_1)\,m_q^{BR_\ast}(\psi_2)}{m_q^{BMS}(\Gamma(q)\backslash G)}\Bigr|\le C_Q\,|G_q|\,\|\psi_1\|_{C^1}\|\psi_2\|_{C^1}\,e^{-\eta t}.\qquad(0.1)
```

Since $`|G_q|=q^3\prod_{p\mid q}(1-p^{-2})\le q^3`$, this is the statement to be proved, with C = 3. (For complex-valued functions the same holds with 4C<sub>Q</sub> instead of C<sub>Q</sub>, because the left side is bilinear before the absolute value is taken.)

### 0.2 What is quoted

* **(Q1)** Bourgain–Varjú [BV, Theorem 1] (arXiv:1006.3365v1; Invent. Math. 188 (2012)): *Let S ⊂ SL<sub>d</sub>(ℤ) be finite and symmetric. Assume that S generates a subgroup 𝒢 < SL<sub>d</sub>(ℤ) which is Zariski dense in SL<sub>d</sub>. Then the Cayley graphs of π<sub>q</sub>(𝒢) with respect to π<sub>q</sub>(S) form a family of expanders, when S is fixed and q runs through the integers. Moreover, there is an integer q<sub>0</sub> such that $`\pi_q(𝒢)=\mathrm{SL}_d(ℤ/qℤ)`$ if q is prime to q<sub>0</sub>.* In [BV], x, y are joined iff y ∈ π<sub>q</sub>(S)x, and "expanders" means that $`𝖼=\min\{|\partial X|/|X|:\ 0<|X|\le|\text{vertices}|/2\}`$ is bounded away from 0, ∂X being the set of edges leaving X.
* **(Q2)** Discrete Cheeger inequality (Dodziuk, Alon–Milman; [HLW, Theorem 2.4]): for a finite k-regular graph with adjacency matrix Adj and f orthogonal to the constants, $`\langle(k-\mathrm{Adj})f,f\rangle\ge\frac{𝖼^2}{2k}\|f\|^2`$. (For complex f apply this to the real and the imaginary part.)
* **(Q3)** Standard facts on a non-elementary, torsion-free, convex cocompact Fuchsian group Γ̄ (Patterson, Sullivan): a conformal density of dimension δ on Λ exists; Λ is the smallest non-empty closed invariant subset of ∂ℍ<sup>2</sup>; non-trivial elements are hyperbolic with fixed points in Λ; Γ̄ acts freely and properly discontinuously on $`ℍ^2\cup(\partialℍ^2\setminus\Lambda)`$ with compact quotient; moreover 0 < δ ≤ 1, and δ < 1 if Γ̄\\ℍ<sup>2</sup> has infinite area. (This is the case for our Γ: a subgroup of finite index in SL<sub>2</sub>(ℤ) contains a matrix (1,n; 0,1) with n ≥ 1, which is not hyperbolic; so Γ has infinite index in SL<sub>2</sub>(ℤ).)
* **(Q4)** Kato's analytic perturbation theory of an isolated simple eigenvalue.
* **(Q5)** A compact connected orientable surface with non-empty boundary is a closed disc with finitely many 1-handles attached.
* **(Q6)** Elementary textbook facts: maps from simply connected (locally path connected) spaces lift to coverings; a simple arc in the closed disc that joins two different boundary points and is otherwise in the interior separates the disc into two components; (1,1; 0,1) and (1,0; 1,1) generate SL<sub>2</sub>(ℤ), and $`\mathrm{SL}_2(ℤ)\to\mathrm{SL}_2(ℤ/qℤ)`$ is onto; subgroups of free groups are free, and commuting elements of a free group are powers of a common element; proper algebraic subgroups of SL<sub>2</sub> are virtually solvable.

Everything else is proved here. Not used: Markov sections, ℓ<sup>2</sup>-flattening, lower bounds for the dimensions of (new) representations beyond dim ≥ 2, a passage from the BMS form to the Haar form, or any lemma of [OW], [BKM], [MOW], [S].

### 0.3 Plan

1. *Unfolding* (Section 9). Γ = F×{±e} with F free. The matrix coefficient is a sum over w ∈ F of integrals F<sub>t</sub>(w) over G. In suitable coordinates F<sub>t</sub>(w) can be computed for *Haar* measure up to a relative error O(e<sup>−t</sup>): it depends on w only through π<sub>q</sub>(w), sgn c<sub>w</sub>, |c<sub>w</sub>| and the two boundary points w∞, w<sup>−1</sup>∞.
2. *Dirichlet series* (Sections 8, 10). Mellin inversion turns the sum into a contour integral of
   ```math
   𝒵(s;A,B)=\sum_{w\in F\setminus e}\mathrm{sgn}(c_w)^{\vartheta}|c_w|^{-2s}\langle\lambda(w)^{-1}A(w\infty),B(w^{-1}\infty)\rangle,
   ```
   with values in representations of G<sub>q</sub>; ϑ = 1 for the odd functions. This series is expressed by congruence transfer operators ℒ<sub>s</sub>.
3. *Uniform spectral gap* in a strip |Re s − δ| ≤ a, for all b = Im s and with constants independent of q: for |b| ≤ b<sub>0</sub> by (Q1) and an elementary lemma that allows arbitrary phases (Sections 4, 5); for |b| ≥ b<sub>0</sub> by a vector-valued Dolgopyat argument valid for every unitary representation (Section 6).
4. *Main term* (Sections 7, 10). The constants in ℓ<sup>2</sup>(G<sub>q</sub>) give one simple pole at s = δ; its residue is the main term. Everything else is moved to Re s = δ−a<sub>2</sub>.

### 0.4 Constants

A constant is **admissible** if it depends only on Γ (including choices made once for all in terms of Γ). C, c > 0 denote admissible constants that may change from line to line; numbered constants are fixed. Constants that depend also on the compact set Q are written C<sub>Q</sub>, c<sub>Q</sub>; C<sub>Q</sub> may change from line to line, c<sub>Q</sub> is fixed in Lemma 9.2, and t<sub>Q</sub> is increased in Section 12. No constant depends on q, on a representation or its dimension, on t, on ψ<sub>1</sub>, ψ<sub>2</sub>, or on s = σ+ib; every such dependence is displayed. A list is in Section 11. (The letter η denotes the exponent in (0.1) and, in Sections 8–12, also a point of I; no confusion will arise.)

### 0.5 Coordinates, measures, norms

For g = (a,b; c,d) ∈ G (rows (a,b) and (c,d)) put c(g) = c, d(g) = d,
```math
g^+=g\infty=a/c,\qquad g^-=g0=b/d,\qquad s(g)=\log|c/d|.
```
Then $`(ga_t)^\pm=g^\pm`$, $`c(ga_t)=e^{t/2}c`$, $`d(ga_t)=e^{-t/2}d`$, $`s(ga_t)=s(g)+t`$, and
```math
g^+-g^-=1/(cd).\qquad(0.2)
```
For γ ∈ G and real x with c<sub>γ</sub> x + d<sub>γ</sub> ≠ 0 put $`J_\gamma(x)=(c_\gamma x+d_\gamma)^{-2}=\gamma'(x)`$. Then
```math
|\gamma x-\gamma y|^2=J_\gamma(x)J_\gamma(y)|x-y|^2,\qquad J_{\gamma\gamma'}(x)=J_\gamma(\gamma'x)J_{\gamma'}(x).\qquad(0.3)
```

*The density.* Let {μ<sub>z</sub>} be the Patterson–Sullivan density: $`\gamma_\ast\mu_z=\mu_{\gamma z}`$ and $`d\mu_z/d\mu_{z'}(\xi)=e^{\delta\beta_\xi(z',z)}`$, where $`\beta_\xi(z',z)=\lim d(\xi_t,z')-d(\xi_t,z)`$. With $`\mathrm{Pois}(z,x)=\mathrm{Im}\,z/|z-x|^2`$ one has $`e^{\beta_x(z',z)}=\mathrm{Pois}(z,x)/\mathrm{Pois}(z',x)`$, $`\mathrm{Pois}(\gamma z,\gamma x)=\mathrm{Pois}(z,x)/J_\gamma(x)`$, and by direct computation $`\mathrm{Pois}(gi,g^+)=c^2`$, $`\mathrm{Pois}(gi,g^-)=d^2`$. In Section 1 we reduce to the case that Λ is a compact subset of ℝ. Then $`d\mu(x):=(1+x^2)^\delta d\mu_i(x)`$ is a finite measure with support Λ and $`\mu_z=\mathrm{Pois}(z,\cdot)^\delta\mu`$; writing $`\mu_{\gamma z}(\gamma A)=\mu_z(A)`$ in terms of μ gives
```math
\mu(\gamma A)=\int_AJ_\gamma^\delta\,d\mu\qquad(\gamma\in\Gamma,\ A\subset\Lambda\text{ Borel}).\qquad(0.4)
```

*The four measures.* Oh–Winter define, for $`u\in T^1ℍ^2=\mathrm{PSL}_2(ℝ)`$, $`s'=\beta_{u^-}(o,u)`$ and m<sub>o</sub> the invariant probability measure on ∂ℍ<sup>2</sup>,
```math
\begin{aligned} d\tilde m^{BMS}&=e^{\delta\beta_{u^+}(o,u)}e^{\delta\beta_{u^-}(o,u)}d\mu_o(u^+)d\mu_o(u^-)ds', & d\tilde m^{BR}&=e^{\beta_{u^+}(o,u)}e^{\delta\beta_{u^-}(o,u)}dm_o(u^+)d\mu_o(u^-)ds',\\ d\tilde m^{BR_\ast}&=e^{\delta\beta_{u^+}(o,u)}e^{\beta_{u^-}(o,u)}d\mu_o(u^+)dm_o(u^-)ds', & d\tilde m^{Haar}&=e^{\beta_{u^+}(o,u)}e^{\beta_{u^-}(o,u)}dm_o(u^+)dm_o(u^-)ds'. \end{aligned}
```
They do not depend on o. Take o = i; then $`dm_i=\pi^{-1}(1+x^2)^{-1}dx`$, and $`s'=\log(d^2(1+y^2))=-s(g)-\log|x-y|+\log(1+y^2)`$, so ds′ and ds agree up to orientation. With x = g<sup>+</sup>, y = g<sup>−</sup>, s = s(g):
```math
\begin{aligned} d\tilde m^{BMS}&=|x-y|^{-2\delta}\,d\mu(x)\,d\mu(y)\,ds, & d\tilde m^{BR}&=\pi^{-1}c^2|d|^{2\delta}\,dx\,d\mu(y)\,ds,\\ d\tilde m^{BR_\ast}&=\pi^{-1}|c|^{2\delta}d^2\,d\mu(x)\,dy\,ds, & d\tilde m^{Haar}&=\pi^{-2}|x-y|^{-2}\,dx\,dy\,ds. \end{aligned}\qquad(0.5)
```
On G = SL<sub>2</sub>(ℝ) we take the pull-backs, i.e. the same local expression on both sheets ±g. All four are left Γ-invariant and induce measures on Γ(q)\\G by
```math
\int_{\Gamma(q)\backslash G}\sum_{\gamma\in\Gamma(q)}\varphi(\gamma g)\,dm_q(g)=\int_G\varphi\,d\tilde m\qquad(\varphi\in C_c(G)).\qquad(0.6)
```
So m<sub>q</sub> is locally the same measure as m = m<sub>1</sub> on Γ\\G (its lift). *Normalisation.* The four measures must be built from the same density {μ<sub>z</sub>} and the same measure ds; this is the compatible normalisation. Then the choice of the density is irrelevant: replacing μ<sub>z</sub> by cμ<sub>z</sub> multiplies m<sub>q</sub><sup>BMS</sup> by c<sup>2</sup> and m<sub>q</sub><sup>BR</sup>, $`m_q^{BR_\ast}`$ by c, and the main term in (0.1) does not change. [OW, Section 5] normalise m<sub>q</sub><sup>BMS</sup> to total mass # SL<sub>2</sub>(ℤ/qℤ); by Lemma 7.3 this amounts to the choice of the density for which κ<sub>∗</sub> = 1, for all q at the same time. Multiplying all four measures by κ > 0 (in particular dg by κ) multiplies both terms on the left of (0.1) by κ.

*Charts.* For c ≠ 0 resp. d ≠ 0,
```math
g_{x,c,d}:=(xc,\ xd-1/c;\ c,\ d),\ \ (g_{x,c,d})^+=x;\qquad g^{[y,c,d]}:=(yc+1/d,\ yd;\ c,\ d),\ \ (g^{[y,c,d]})^-=y.\qquad(0.7)
```
At fixed x we have y = x−1/(cd), s = log|c/d|, so $`dy\,ds=2(cd)^{-2}dc\,dd`$; similarly $`dx\,ds=2(cd)^{-2}dc\,dd`$ at fixed y. (The map (c,d) ↦ (y,s) is two-to-one; ±(c,d) are the two sheets.) By (0.2) and (0.5), on G,
```math
d\tilde m^{Haar}=\tfrac2{\pi^2}dx\,dc\,dd=\tfrac2{\pi^2}dy\,dc\,dd,\quad d\tilde m^{BR}=\tfrac2\pi|d|^{2\delta-2}d\mu(y)\,dc\,dd,\quad d\tilde m^{BR_\ast}=\tfrac2\pi|c|^{2\delta-2}d\mu(x)\,dc\,dd.\qquad(0.8)
```

*Norms.* Fix a basis X<sub>1</sub>, X<sub>2</sub>, X<sub>3</sub> of $`{𝔰𝔩}_2(ℝ)`$, acting by differentiation from the right. $`\|\psi\|_{C^1}=\sup|\psi|+\sum_i\sup|X_i\psi|`$, also for functions with values in a Hilbert space. These norms are invariant under left translations.

---

## 1. Schottky coding

**Lemma 1.1.** There are 𝗉 ∈ SL<sub>2</sub>(ℝ), an integer r ≥ 2, pairwise disjoint compact intervals $`I_1,\dots,I_{2r}\subsetℝ`$ of positive length, and matrices $`g_1,\dots,g_{2r}\in 𝗉\Gamma𝗉^{-1}`$ such that, with $`\bar i:=i\pm r\in\{1,\dots,2r\}`$ and ℝ̂ = ℝ∪{∞}:

(a) $`g_{\bar i}=g_i^{-1}`$, and g<sub>i</sub> maps ℝ̂∖int I<sub>ī</sub> onto I<sub>i</sub>;
(b) $`F:=\langle g_1,\dots,g_r\rangle`$ is free on g<sub>1</sub>, …, g<sub>r</sub>, and $`𝗉\Gamma𝗉^{-1}=F\times\{\pm e\}`$;
(c) $`𝗉\Lambda\subset\bigcup_i\mathrm{int}\,I_i`$.

*Proof.* Let Γ̄ be the image of Γ in PSL<sub>2</sub>(ℝ). If γ<sup>n</sup> = ±e then γ has finite order, so γ = ±e; thus Γ̄ is torsion-free. Let $`\tilde X=ℍ^2\cup(\partialℍ^2\setminus\Lambda)`$ and X = Γ̄\\X̃, a compact connected orientable surface by (Q3). Its boundary $`\bar\Gamma\backslash(\partialℍ^2\setminus\Lambda)`$ is not empty. Otherwise Γ̄\\ℍ<sup>2</sup> would be compact, so for some R<sub>1</sub> the balls of radius R<sub>1</sub> about the points γi, γ ∈ Γ̄, would cover ℍ<sup>2</sup>; comparing areas, $`\#\{\gamma\in\bar\Gamma:d(i,\gamma i)\le R\}\ge ce^R`$ for large R, and δ ≥ 1, against δ < 1. X̃ is contractible, so π<sub>1</sub>(X) ≅ Γ̄. By (Q5) X is a disc with r handles, Γ̄ is free of rank r, and r ≥ 2 because Γ̄ is non-elementary. The cocores of the handles are disjoint embedded arcs A<sub>1</sub>, …, A<sub>r</sub> ⊂ X, each meeting ∂X exactly in its two end points, and X∖⋃A<sub>k</sub> is connected and simply connected.

*Lifts.* Cutting X along the arcs gives a closed disc X′; its boundary contains two copies of each A<sub>k</sub>, one for each side of A<sub>k</sub>. As X′ is simply connected, the natural map X′ → X lifts to a map X′ → X̃. Let Ȳ be the image of one lift, a compact set, and Y ⊂ Ȳ the image of the complement of the 2r copies of the arcs. Then Y is mapped homeomorphically onto X∖⋃A<sub>k</sub> and is a component of the preimage of this open set, Ȳ is the closure of Y, the translates γY, γ ∈ Γ̄, are pairwise disjoint, and the sets γȲ cover X̃.

*Sides.* A lift α̃ of A<sub>k</sub> is a compact arc in the closed disc 𝔻 = ℍ<sup>2</sup>∪∂ℍ<sup>2</sup>, with two different end points in ∂ℍ<sup>2</sup>∖Λ and otherwise in ℍ<sup>2</sup>; so 𝔻∖α̃ has two components. A<sub>k</sub> has a product neighbourhood A<sub>k</sub>×(−1,1) in its handle. It lifts to a neighbourhood 𝒰 of α̃ in X̃, which is also a neighbourhood in 𝔻 since Λ is closed, and 𝒰∖α̃ consists of two connected halves. Each component of 𝔻∖α̃ contains exactly one half: a component is open but not closed in the connected space 𝔻, so it has points in 𝒰∖α̃ and hence contains a half; and there are two components and two halves. It follows that α̃ lies in the closure of both components, and that the two open arcs into which the end points of α̃ divide ∂ℍ<sup>2</sup> lie in different components (near an end point of α̃ they belong to different halves).

*Half planes.* Y is connected and meets no lift of an arc, so it lies in one component of 𝔻∖α̃ for every lift α̃. Hence the two copies of A<sub>k</sub> in X′ go to different lifts: they come from the two sides of A<sub>k</sub>, and if both went to α̃, then Y would contain both halves of 𝒰, i.e. points of both components. So Ȳ∖Y consists of exactly 2r different lifts $`\tilde\alpha_1,\dots,\tilde\alpha_{2r}`$; they are pairwise disjoint, end points included. Let O<sub>j</sub> be the component of 𝔻∖α̃<sub>j</sub> that does not contain Y. For j ≠ k the arc α̃<sub>k</sub> lies in the closure of Y and is disjoint from α̃<sub>j</sub>, so $`\tilde\alpha_k\cap O_j=\emptyset`$, and symmetrically $`\tilde\alpha_j\cap O_k=\emptyset`$. So O<sub>j</sub>, being connected, is contained in O<sub>k</sub> or disjoint from it; in the first case $`\tilde\alpha_j\subset\overline{O_j}\setminus\tilde\alpha_k\subset O_k`$, which is excluded. So the O<sub>j</sub> are pairwise disjoint, and so are the closed arcs I<sub>j</sub> of ∂ℍ<sup>2</sup> with interior O<sub>j</sub>∩∂ℍ<sup>2</sup> (their end points are those of α̃<sub>j</sub>).

*Side pairings.* Let 𝒰<sub>j</sub> be the neighbourhood 𝒰 of α̃<sub>j</sub>. Its halves are connected and meet no lift of an arc, so each lies in one translate of Y. One half lies in Y; the other one lies in O<sub>j</sub> and in exactly one translate g<sub>j</sub> Y, g<sub>j</sub> ∈ Γ̄∖{e}. The arc $`g_j^{-1}\tilde\alpha_j`$ is one of the arcs α̃<sub>i</sub>, say α̃<sub>ȷ̄</sub>, and the translate on its other side is g<sub>j</sub><sup>−1</sup>Y; so $`g_{\bar\jmath}=g_j^{-1}`$. If ȷ̄ = j, the homeomorphism g<sub>j</sub> of the compact arc α̃<sub>j</sub> would have a fixed point, against freeness. We number the sides so that ȷ̄ = j±r. As g<sub>j</sub> Y is connected, does not meet α̃<sub>j</sub> and has points in O<sub>j</sub>, it lies in O<sub>j</sub>. So g<sub>j</sub> maps α̃<sub>ȷ̄</sub> to α̃<sub>j</sub> and Y into O<sub>j</sub>; hence it maps $`𝔻\setminus(O_{\bar\jmath}\cup\tilde\alpha_{\bar\jmath})`$ onto O<sub>j</sub>; on the circle this is $`g_j(\partialℍ^2\setminus\mathrm{int}\,I_{\bar\jmath})=I_j`$. The g<sub>j</sub> generate Γ̄: every point of γȲ has a neighbourhood in X̃ that is covered by γȲ and the sets γg<sub>j</sub> Ȳ. So for each coset $`𝒳=\gamma\langle g_1,\dots,g_{2r}\rangle`$ the set $`\bigcup_{\gamma'\in𝒳}\gamma'\bar Y`$ is open in X̃. These sets are disjoint for different cosets: a common point of γȲ and γ′Ȳ, γ ≠ γ′, lies on some γα̃<sub>j</sub>, and near it there are only γα̃<sub>j</sub> and parts of γY and γg<sub>j</sub> Y, hence γ′ = γg<sub>j</sub>. As X̃ is connected, there is only one coset.

*Normalisation.* The complement of ⋃I<sub>j</sub> in ∂ℍ<sup>2</sup> is open, and it is non-empty because the circle is connected and hence not a disjoint union of 2r ≥ 2 non-empty closed arcs. Choose 𝗉 ∈ SL<sub>2</sub>(ℝ) that moves one of its points to ∞ and replace Γ, Λ, I<sub>j</sub>, g<sub>j</sub> by their images. Then the I<sub>j</sub> are compact intervals in ℝ. Choose matrices in 𝗉Γ𝗉<sup>−1</sup> that represent g<sub>1</sub>, …, g<sub>r</sub>, and their inverses for $`g_{r+1},\dots,g_{2r}`$. This gives (a). If $`w=g_{i_1}\cdots g_{i_n}`$, n ≥ 1, is reduced ($`i_{k+1}\neq\bar\imath_k`$), then $`w\infty\in I_{i_1}`$ by (a) and induction, so w∞ ≠ ∞ and w ≠ ±e. Hence F is free on g<sub>1</sub>, …, g<sub>r</sub> and −e ∉ F; as F maps onto 𝗉Γ̄𝗉<sup>−1</sup>, (b) follows.

*(c).* The end points of the I<sub>j</sub> are not in Λ by construction. Let 𝒞<sub>n</sub> be the union of the sets $`w(\hat{ℝ}\setminus\mathrm{int}\,I_{\bar\imath_n})`$ over all reduced $`w=g_{i_1}\cdots g_{i_n}`$. These sets are compact, non-empty and decreasing in n, and 𝒞<sub>1</sub> = ⋃I<sub>j</sub>. For n ≥ 2 and |w| = n, g<sub>i</sub> w is reduced of length n±1 with the same last letter, so $`g_i𝒞_n\subset𝒞_{n+1}\cup𝒞_{n-1}\subset𝒞_{n-1}`$. So ⋂<sub>n</sub> 𝒞<sub>n</sub> is a non-empty closed invariant set; it contains Λ by minimality. Thus Λ ⊂ ⋃I<sub>j</sub>. □

(That Γ̄ is a classical Schottky group is a theorem of Button, quoted in [OW]; the above is all we need.)

**Reduction 1.2.** The map $`\Gamma(q)g\mapsto 𝗉\Gamma(q)𝗉^{-1}\cdot 𝗉g`$ commutes with right translations; hence it respects a<sub>t</sub> and the C<sup>1</sup> norms. It carries the measures m<sub>q</sub> of Γ to those of 𝗉Γ𝗉<sup>−1</sup> (built from the density $`𝗉_\ast\mu_{𝗉^{-1}z}`$), because the definitions in 0.5 are equivariant. So **from now on we write Γ, Λ, Γ(q) for $`𝗉\Gamma𝗉^{-1},𝗉\Lambda,𝗉\Gamma(q)𝗉^{-1}`$**, and π<sub>q</sub>: Γ → G<sub>q</sub> for $`𝗉\gamma𝗉^{-1}\mapsto\gamma\bmod q`$; its kernel is Γ(q). Now Λ ⊂ ℝ is compact and (0.4) holds. The arithmetic of Γ is used only in Section 4, for finite subsets of the original group $`𝗉^{-1}\Gamma𝗉\subset\mathrm{SL}_2(ℤ)`$.

---

## 2. Distortion and the measure μ

*Words.* 𝒜 = {1,…,2r} is the set of letters. 𝒲<sub>n</sub> is the set of reduced words $`w=g_{i_1}\cdots g_{i_n}\in F`$; |w| = n; 𝒲<sub>0</sub> = {e}. For w ∈ F and j ∈ 𝒜 we write w → j if w = e or the last letter i<sub>n</sub> of w satisfies i<sub>n</sub> ≠ ȷ̄, i.e. if wg<sub>j</sub> is reduced. Constants: $`d_0=\min_{i\ne j}\mathrm{dist}(I_i,I_j)>0`$, $`R_0=\mathrm{diam}\bigcup I_i`$, $`d_1=\mathrm{dist}(\Lambda,ℝ\setminus\bigcup\mathrm{int}\,I_i)>0`$.

Let w ∈ 𝒲<sub>n</sub>, n ≥ 1. By Lemma 1.1(a), $`w\infty\in I_{i_1}`$ and $`w^{-1}\infty\in I_{\bar\imath_n}`$. So c<sub>w</sub> ≠ 0, $`c_wx+d_w=c_w(x-w^{-1}\infty)`$, and
```math
J_w(x)=\frac{|c_w|^{-2}}{|x-w^{-1}\infty|^2},\quad |wx-wy|=\frac{|c_w|^{-2}|x-y|}{|x-w^{-1}\infty||y-w^{-1}\infty|},\quad |wx-w\infty|=\frac{|c_w|^{-2}}{|x-w^{-1}\infty|}.\qquad(2.1)
```
If w → j and x ∈ I<sub>j</sub>, then w<sup>−1</sup>∞ lies in a different interval than x, so
```math
d_0\le|x-w^{-1}\infty|\le R_0.\qquad(2.2)
```
We call $`\bigcup_{j:\,w\to j}I_j`$ the admissible set of w.

**Lemma 2.1.** There are admissible θ ∈ (0,1) and $`C_0,C_1,C_2\ge1`$ such that for n ≥ 1, w ∈ 𝒲<sub>n</sub> and x, y in the admissible set of w (possibly in different intervals):

(a) $`R_0^{-2}|c_w|^{-2}\le J_w(x)\le d_0^{-2}|c_w|^{-2}`$, $`\ J_w(x)/J_w(y)\le(R_0/d_0)^2`$, $`\ |(\log J_w)'(x)|\le2/d_0`$;
(b) $`|c_w|^{-2}\le C_0\theta^n`$ and $`J_w(x)\le C_2\theta^n`$;
(c) $`|\log J_w(x)|\le C_1n`$ and $`|c_w|^2\le d_0^{-2}e^{C_1n}`$;
(d) $`|wx-wy|\le C_0R_0d_0^{-2}\theta^n`$ and $`|wx-w\infty|\le C_0d_0^{-1}\theta^n`$.

*Proof.* (a) is (2.1), (2.2), and $`(\log J_w)'(x)=-2/(x-w^{-1}\infty)`$. (b) For i ≠ ȷ̄ the interval g<sub>i</sub> I<sub>j</sub> is a proper subinterval of I<sub>i</sub>, because I<sub>i</sub> contains the 2r−1 ≥ 3 disjoint intervals g<sub>i</sub> I<sub>l</sub>, l ≠ ı̄. Put $`\theta=1-(d_0/R_0)^2\min_{i\ne\bar\jmath}|I_i\setminus g_iI_j|/|I_i|\in(0,1)`$. Let w = ug<sub>i</sub> with w → j. By (a) (trivially, if u = e) the density J<sub>u</sub> varies on I<sub>i</sub> at most by the factor (R<sub>0</sub>/d<sub>0</sub>)<sup>2</sup>, so $`|wI_j|=|uI_i|-|u(I_i\setminus g_iI_j)|\le\theta|uI_i|`$. By induction $`|wI_j|\le\theta^nR_0`$. Also $`|wI_j|=\int_{I_j}J_w\ge|I_j|R_0^{-2}|c_w|^{-2}`$. So the first bound holds with $`C_0=\max(1,R_0^3/\min_j|I_j|)`$, and the second with $`C_2=\max(1,C_0d_0^{-2})`$. (c) By the chain rule log J<sub>w</sub>(x) is a sum of n terms $`\log J_{g_i}(x')`$ with x′ ∈ I<sub>l</sub>, l ≠ ı̄; let C<sub>1</sub> ≥ 1 bound their absolute values. The second bound follows from (a). (d) is (2.1), (2.2) and (b). □

For w ∈ 𝒲<sub>n</sub>, n ≥ 1, with last letter i<sub>n</sub> put $`\Lambda_w:=w(\Lambda\setminus I_{\bar\imath_n})`$.

**Lemma 2.2.** Λ is the disjoint union of the Λ<sub>w</sub>, w ∈ 𝒲<sub>n</sub>; Λ<sub>w</sub> is the disjoint union of the Λ<sub>wg<sub>j</sub></sub>, w → j. There is an admissible C<sub>4</sub> ≥ 1 with, for all n ≥ 1, w ∈ 𝒲<sub>n</sub>, T ≥ 1,
```math
C_4^{-1}|c_w|^{-2\delta}\le\mu(\Lambda_w)\le C_4|c_w|^{-2\delta},\quad C_4^{-1}\le\sum_{w\in𝒲_n}|c_w|^{-2\delta}\le C_4,\quad \#\{w\in F\setminus e:|c_w|\le T\}\le C_4(1+\log T)T^{2\delta}.
```

*Proof.* By Lemma 1.1 and invariance $`\Lambda\cap I_i=g_i(\Lambda\setminus I_{\bar\imath})`$; this gives the decompositions. By (0.4) and Lemma 2.1(a), $`\mu(\Lambda_w)=\int_{\Lambda\setminus I_{\bar\imath_n}}J_w^\delta d\mu`$ lies between $`R_0^{-2\delta}|c_w|^{-2\delta}\min_i\mu(\Lambda\setminus I_i)`$ and $`d_0^{-2\delta}|c_w|^{-2\delta}\mu(\Lambda)`$. The minimum is positive because supp μ = Λ (the support is closed, invariant and non-empty) and every Λ∩I<sub>j</sub> is non-empty (it contains the attracting fixed point of g<sub>j</sub>) and relatively open in Λ. Summing over 𝒲<sub>n</sub> gives the second claim. If |c<sub>w</sub>| ≤ T then |w| ≤ C(1 + log T) by Lemma 2.1(b), and for each n, $`\#\{w\in𝒲_n:|c_w|\le T\}\le T^{2\delta}\sum_{𝒲_n}|c_w|^{-2\delta}`$. □

**Lemma 2.3.** There are admissible C<sub>A</sub> ≥ 1, c<sub>A</sub> ∈ (0,1) such that for all x ∈ Λ, 0 < ϱ ≤ 1:
(a) $`C_A^{-1}\varrho^\delta\le\mu([x-\varrho,x+\varrho])\le C_A\varrho^\delta`$; (b) there is x′ ∈ Λ with $`c_A\varrho\le|x-x'|\le\varrho`$.
In particular μ has no atoms and Λ has no isolated points.

*Proof.* (a) Let w<sub>n</sub> ∈ 𝒲<sub>n</sub> be the words with x ∈ Λ<sub>w<sub>n</sub></sub>. The sets Λ<sub>w<sub>n</sub></sub> decrease (Lemma 2.2), and their diameters tend to 0 (Lemma 2.1(d)). Let $`\varrho_n=|c_{w_n}|^{-2}`$ for n ≥ 1, ϱ<sub>0</sub> := R<sub>0</sub><sup>2</sup>. *Upper bound.* Let y ∈ Λ, y ≠ x, and let n ≥ 0 be maximal with y ∈ Λ<sub>w<sub>n</sub></sub> (Λ<sub>e</sub> := Λ). Then $`w_n^{-1}x,w_n^{-1}y`$ lie in different intervals, both in the admissible set of w<sub>n</sub>; so $`|x-y|\ge\varrho_nd_0/R_0^2`$ by (2.1). Let m be the smallest index with $`\varrho_md_0/R_0^2\le\varrho`$ (it exists as ϱ<sub>n</sub> → 0). Then $`\Lambda\cap[x-\varrho,x+\varrho]\subset\Lambda_{w_m}`$, so its measure is $`\le C\varrho_m^\delta\le C\varrho^\delta`$ if m ≥ 1; if m = 0 then ϱ ≥ d<sub>0</sub> and the bound is trivial. *Lower bound.* $`\mathrm{diam}\,\Lambda_{w_n}\le\varrho_nR_0/d_0^2`$. Let m ≥ 1 be the smallest index with $`\varrho_mR_0/d_0^2\le\varrho`$. Then $`\mu([x-\varrho,x+\varrho])\ge\mu(\Lambda_{w_m})\ge C_4^{-1}\varrho_m^\delta`$. If m ≥ 2, then $`\varrho_{m-1}>\varrho d_0^2/R_0`$, and $`\varrho_m\ge d_0^2J_{w_m}\ge d_0^2e^{-C_1}R_0^{-2}\varrho_{m-1}`$ by the chain rule and Lemma 2.1(a),(c). If m = 1, $`\varrho_1\ge\min_i|c_{g_i}|^{-2}\ge c\varrho`$.
(b) Take $`c_A=(2C_A^2)^{-1/\delta}`$. Then $`\mu([x-c_A\varrho,x+c_A\varrho])\le\frac12C_A^{-1}\varrho^\delta<\mu([x-\varrho,x+\varrho])`$. □

Finally, for letters a, j let
```math
𝒱_{a,j}:=\{g_lg_m\in𝒲_2:\ l\ne\bar a,\ m\ne\bar l,\ m\ne\bar\jmath\}.\qquad(2.3)
```
These are the v ∈ 𝒲<sub>2</sub> such that uv is reduced and uv → j whenever u has last letter a.

---

## 3. Transfer operators

### 3.1 Definition

I = ⋃I<sub>j</sub>. For a finite-dimensional Hilbert space V (scalar product linear in the first variable) C<sup>1</sup>(I; V) is the space of functions that are C<sup>1</sup> on every I<sub>j</sub>; $`\|H\|_{C^1}=\|H\|_\infty+\|H'\|_\infty`$.

For w → j and x ∈ I<sub>j</sub> let $`\varepsilon_w(x)=\mathrm{sgn}(c_wx+d_w)\in\{\pm1\}`$. By (2.2) it is constant on I<sub>j</sub>. From $`c_{ww'}x+d_{ww'}=(c_w\cdot w'x+d_w)(c_{w'}x+d_{w'})`$ we get $`\varepsilon_{ww'}(x)=\varepsilon_w(w'x)\varepsilon_{w'}(x)`$.

Let (ρ,V) be a finite-dimensional unitary representation of F and ϑ ∈ {0,1}. Put $`U_w(x)=\varepsilon_w(x)^\vartheta\rho(w)`$; this is unitary, locally constant in x, and $`U_{ww'}(x)=U_w(w'x)U_{w'}(x)`$. For s = σ+ib ∈ ℂ define on C<sup>1</sup>(I; V)
```math
ℒ_sH(x)=\sum_{i\neq\bar\jmath}J_{g_i}(x)^sU_{g_i}(x)^{-1}H(g_ix),\quad\text{hence}\quad ℒ_s^nH(x)=\sum_{w\in𝒲_n,\,w\to j}J_w(x)^sU_w(x)^{-1}H(wx)\qquad(x\in I_j).\qquad(3.1)
```
"**Untwisted**" means V = ℂ, ρ = 1, ϑ = 0.

### 3.2 Normalisation

**Lemma 3.1** (untwisted case). For x ∈ I<sub>j</sub> let $`h_0(x)=\int_{\Lambda\setminus I_j}|x-\xi|^{-2\delta}d\mu(\xi)`$. Then h<sub>0</sub> is smooth and positive on I, $`|h_0'|\le(2/d_0)h_0`$, ℒ<sub>δ</sub> h<sub>0</sub> = h<sub>0</sub>, and $`\intℒ_\delta f\,d\mu=\int f\,d\mu`$ for f ∈ C(I).

*Proof.* The first two claims follow from |x−ξ| ≥ d<sub>0</sub>, μ(Λ∖I<sub>j</sub>) > 0 and δ < 1. Let x ∈ I<sub>j</sub>, i ≠ ȷ̄. Since $`\Lambda\setminus I_i=g_i(\Lambda\cap I_{\bar\imath})`$, substituting ξ = g<sub>i</sub> η and using (0.3), (0.4),
```math
h_0(g_ix)=\int_{\Lambda\cap I_{\bar\imath}}J_{g_i}(x)^{-\delta}J_{g_i}(\eta)^{-\delta}|x-\eta|^{-2\delta}J_{g_i}(\eta)^\delta d\mu(\eta)=J_{g_i}(x)^{-\delta}\int_{\Lambda\cap I_{\bar\imath}}|x-\eta|^{-2\delta}d\mu(\eta).
```
Summing over i ≠ ȷ̄ gives $`ℒ_\delta h_0(x)=h_0(x)`$. By (0.4), $`\intℒ_\delta f\,d\mu=\sum_j\sum_{i\ne\bar\jmath}\int_{g_i(\Lambda\cap I_j)}f\,d\mu=\sum_i\int_{\Lambda\cap I_i}f\,d\mu`$. □

Let $`H_+=\sup h_0/\inf h_0`$ and let $`\nu=h_0\mu/\mu(h_0)`$, a probability measure on Λ. Put $`\widehat{ℒ}_s=h_0^{-1}ℒ_sh_0`$, so that
```math
\widehat{ℒ}_s^nH(x)=\sum_{w\in𝒲_n,\,w\to j}\widehat J_{w,s}(x)U_w(x)^{-1}H(wx),\qquad \widehat J_{w,s}(x)=J_w(x)^s\,h_0(wx)/h_0(x).\qquad(3.2)
```
Let L be the untwisted operator ℒ̂<sub>δ</sub> on scalar functions. It is positive, L1 = 1, $`\int Lf\,d\nu=\int f\,d\nu`$.

**Lemma 3.2.** Let 0 < σ ≤ 2, n ≥ 0, w ∈ 𝒲<sub>n</sub>, w → j, x ∈ I<sub>j</sub>, and $`C_3=2d_0^{-1}(C_2+3)`$.
(a) $`|\widehat J_{w,s}|=\widehat J_{w,\sigma}`$ and $`|\widehat J_{w,s}'|\le C_3(1+|b|)\widehat J_{w,\sigma}`$.
(b) $`\sum_w\widehat J_{w,\sigma}(x)f(wx)\le e^{C_1|\sigma-\delta|n}L^nf(x)`$ for f ≥ 0.
(c) $`|\widehat{ℒ}_s^nH|\le e^{C_1|\sigma-\delta|n}L^n|H|`$ and $`\|(\widehat{ℒ}_s^nH)'\|_\infty\le e^{C_1|\sigma-\delta|n}\bigl(C_3(1+|b|)\|H\|_\infty+C_2\theta^n\|H'\|_\infty\bigr)`$.

*Proof.* The logarithmic derivative of Ĵ<sub>w,s</sub> is $`s(\log J_w)'(x)+(\log h_0)'(wx)J_w(x)-(\log h_0)'(x)`$, of absolute value $`\le\frac2{d_0}(2+|b|+C_2+1)`$; this gives (a) (for n = 0 the derivative is 0). (b) follows from $`\widehat J_{w,\sigma}=J_w^{\sigma-\delta}\widehat J_{w,\delta}`$ and Lemma 2.1(c). (c) follows from (a), (b), J<sub>w</sub> ≤ C<sub>2</sub>θ<sup>n</sup> and the unitarity and local constancy of U<sub>w</sub>. □

For f: I → ℂ let Lip(f) be the largest Lipschitz constant of the restrictions f|<sub>I<sub>j</sub></sub>.

**Lemma 3.3.** There are admissible θ<sub>2</sub> ∈ (0,1), C<sub>5</sub> ≥ 1 with $`\sup_I|L^nf-\nu(f)|\le C_5\theta_2^n(\|f\|_\infty+\mathrm{Lip}(f))`$ for all n ≥ 0 and f: I → ℂ with Lip(f) < ∞.

*Proof.* Treating real and imaginary parts separately we may assume f real. Let $`\mathrm{osc}(f)=\sup_If-\inf_If`$. Then
```math
\mathrm{Lip}(L^nf)\le C_3\,\mathrm{osc}(f)+C_2\theta^n\mathrm{Lip}(f).
```
Indeed, as L1 = 1 we may assume inf f = 0, so that ‖f‖<sub>∞</sub> = osc(f). For x, x′ ∈ I<sub>j</sub> write $`\widehat J_{w,\delta}(x)f(wx)-\widehat J_{w,\delta}(x')f(wx')=(\widehat J_{w,\delta}(x)-\widehat J_{w,\delta}(x'))f(wx)+\widehat J_{w,\delta}(x')(f(wx)-f(wx'))`$ and sum over w. By Lemma 3.2(a) with b = 0 and $`\sum_w\widehat J_{w,\delta}=1`$ the first terms contribute at most $`C_3|x-x'|\|f\|_\infty`$; as J<sub>w</sub> ≤ C<sub>2</sub>θ<sup>n</sup>, the second contribute at most $`C_2\theta^n|x-x'|\mathrm{Lip}(f)`$.

Let n ≥ 3, x ∈ I<sub>j</sub>, y ∈ I<sub>j′</sub>. For u ∈ 𝒲<sub>n−2</sub> with last letter a let $`M_u(x)=\sum_{v\in𝒱_{a,j}}\widehat J_{uv,\delta}(x)`$. By Lemma 2.1, $`\widehat J_{uv,\delta}(x)=J_u(vx)^\delta J_v(x)^\delta h_0(uvx)/h_0(x)\ge c_5|c_u|^{-2\delta}=:m_u`$ with $`c_5=R_0^{-2\delta}e^{-2\delta C_1}/H_+`$. So M<sub>u</sub>(x) ≥ m<sub>u</sub>, and in the same way M<sub>u</sub>(y) ≥ m<sub>u</sub>. Moreover $`\sum_uM_u(x)=1`$ and, by Lemma 2.2, $`1\ge\sum_um_u\ge c_6:=c_5/C_4`$. All points uvx (v ∈ 𝒱<sub>a,j</sub>) and uv′y (v′ ∈ 𝒱<sub>a,j′</sub>) lie in one interval I<sub>i</sub> and, by Lemma 2.1(d) for u, at mutual distance at most $`\delta_n:=C_0R_0d_0^{-2}\theta^{n-2}`$. Assume inf f = 0. With $`f_u^+=\max_vf(uvx)`$ and $`f_u^-=\min_{v'}f(uv'y)`$ we get $`f_u^+\le f_u^-+\delta_n\mathrm{Lip}(f)`$ and
```math
L^nf(x)-L^nf(y)\le\sum_u\bigl[m_uf_u^++(M_u(x)-m_u)\mathrm{osc}(f)\bigr]-\sum_um_uf_u^-\le\delta_n\mathrm{Lip}(f)+(1-c_6)\mathrm{osc}(f).
```
Let $`\|f\|_\star=\mathrm{osc}(f)+\eta'\mathrm{Lip}(f)`$ with $`\eta'=c_6/(2C_3)`$, and fix n<sub>3</sub> ≥ 3 with $`\delta_{n_3}+\eta'C_2\theta^{n_3}\le\eta'/2`$. Then $`\|L^{n_3}f\|_\star\le(1-c_6/2)\|f\|_\star`$. Since osc(Lf) ≤ osc(f) and $`|L^nf(x)-\nu(f)|=|L^nf(x)-\nu(L^nf)|\le\mathrm{osc}(L^nf)`$, the lemma follows. □

---

## 4. Representations of SL<sub>2</sub>(ℤ/qℤ) and expansion with arbitrary phases

### 4.1 What we need about G<sub>q</sub>

**Lemma 4.1.** If (q,6) = 1 then G<sub>q</sub> is perfect. So every non-trivial irreducible unitary representation of G<sub>q</sub> has dimension ≥ 2.

*Proof.* Let u(x) = (1,x; 0,1), $`u^-(x)=(1,0;x,1)`$, D = diag(2,2<sup>−1</sup>). Then $`[D,u(x)]=Du(x)D^{-1}u(-x)=u(4x)u(-x)=u(3x)`$ and $`[D^{-1},u^-(x)]=u^-(3x)`$. As 3 is invertible, all u(x), u<sup>−</sup>(x) are commutators. They generate G<sub>q</sub>, because u(1), u<sup>−</sup>(1) generate SL<sub>2</sub>(ℤ), which maps onto G<sub>q</sub>. A one-dimensional representation is trivial on commutators. □

Besides this we use only general facts on finite groups: every irreducible representation occurs in the regular representation, the trivial one exactly once (the constants); and Schur's lemma.

Let λ be the left regular representation on ℓ<sup>2</sup>(G<sub>q</sub>) (counting measure), $`(\lambda(𝗁)v)(𝗀)=v(𝗁^{-1}𝗀)`$. As −e is central,
```math
\ell^2(G_q)=ℂ1\oplus V_0\oplus V_1,\qquad V_0=\{v:\ v(-𝗀)=v(𝗀),\ \textstyle\sum v=0\},\quad V_1=\{v:\ v(-𝗀)=-v(𝗀)\}\qquad(4.1)
```
is an orthogonal decomposition into invariant subspaces; V<sub>0</sub>, V<sub>1</sub> are direct sums of non-trivial irreducible representations; λ(−e) = (−1)<sup>ϑ</sup> on V<sub>ϑ</sub> and λ(−e) = 1 on ℂ1. (For q = 1, V<sub>0</sub> = V<sub>1</sub> = 0.)

### 4.2 A spectral gap that tolerates phases

**Lemma 4.2.** Let S ⊂ SL<sub>2</sub>(ℤ) be finite, symmetric, and generate a Zariski dense subgroup 𝒢 of SL<sub>2</sub>. There are κ<sub>0</sub>(S) > 0 and q<sub>0</sub>(S) ≥ 1 such that for all q ≥ 2 prime to q<sub>0</sub>(S): π<sub>q</sub>(𝒢) = G<sub>q</sub>, and for every finite-dimensional unitary representation (π,W) of G<sub>q</sub> without non-zero invariant vectors and every ζ ∈ W there is s ∈ S with $`\|\pi(\pi_q(s))\zeta-\zeta\|\ge\kappa_0(S)\|\zeta\|`$.

*Proof.* Let q<sub>0</sub>(S) be the integer from (Q1), 𝖼<sub>S</sub> > 0 the lower bound for the constants 𝖼 of the graphs, $`S_q=\pi_q(S)\setminus\{e\}`$, k = |S<sub>q</sub>| ≤ |S|; k ≥ 1, since π<sub>q</sub>(S) generates G<sub>q</sub> ≠ 1. Removing e from π<sub>q</sub>(S) removes only loops, which belong to no ∂X. The resulting graph is k-regular with $`\mathrm{Adj}=\sum_{s\in S_q}\lambda(s)`$. For f⊥1 in ℓ<sup>2</sup>(G<sub>q</sub>), (Q2) gives $`\sum_{s\in S_q}\|\lambda(s)f-f\|^2=2\langle(k-\mathrm{Adj})f,f\rangle\ge(𝖼_S^2/k)\|f\|^2`$. W is an orthogonal sum of non-trivial irreducible representations, each isomorphic to a subrepresentation of $`\ell^2(G_q)\ominusℂ1`$. So $`\sum_{s\in S_q}\|\pi(s)\zeta-\zeta\|^2\ge(𝖼_S^2/k)\|\zeta\|^2`$, and one of the k terms is at least $`(𝖼_S/k)^2\|\zeta\|^2`$. Take $`\kappa_0(S)=𝖼_S/|S|`$. □

**Lemma 4.3 (gap with arbitrary phases).** Let 𝒱 ⊂ F be finite and such that $`S_{𝒱}=\{v'v^{-1}:v,v'\in𝒱\}`$ generates a Zariski dense subgroup of SL<sub>2</sub>. Let K ≥ 1, $`(q,6q_0(S_{𝒱}))=1`$, and let (ρ,V) be a finite direct sum of non-trivial irreducible unitary representations of G<sub>q</sub>; write ρ(v) = ρ(π<sub>q</sub>(v)). Then for all κ: 𝒱 → ℂ∖{0} with max|κ| ≤ K min|κ|,
```math
\Bigl\|\sum_{v\in𝒱}\kappa(v)\rho(v)^{-1}\Bigr\|\le(1-\eta_{𝒱})\sum_{v\in𝒱}|\kappa(v)|,\qquad \eta_{𝒱}=\frac{\kappa_0(S_{𝒱})^2}{8K^2|𝒱|^2}.
```

(The sets 𝒱, S<sub>𝒱</sub> are conjugated back into SL<sub>2</sub>(ℤ) when Lemma 4.2 is applied; this does not affect π<sub>q</sub> or Zariski density.)

*Proof.* If q = 1, then V = 0 and there is nothing to prove; let q ≥ 2. The operator is block diagonal, so we may assume ρ irreducible; D := dim V ≥ 2 by Lemma 4.1. Write $`\kappa(v)=a_ve^{i\theta_v}`$, a<sub>v</sub> > 0. Let |ξ| = 1 and $`\xi_v=e^{i\theta_v}\rho(v)^{-1}\xi`$. Then
```math
\Bigl(\sum_va_v\Bigr)^2-\Bigl|\sum_va_v\xi_v\Bigr|^2=\tfrac12\sum_{v,v'}a_va_{v'}|\xi_v-\xi_{v'}|^2,\qquad |\xi_v-\xi_{v'}|=\bigl|\rho(v'v^{-1})\xi-e^{i(\theta_{v'}-\theta_v)}\xi\bigr|.\qquad(4.2)
```
The group G<sub>q</sub> acts on the space W of trace-zero endomorphisms of V, with the Hilbert–Schmidt norm, by $`T\mapsto\rho(𝗀)T\rho(𝗀)^{-1}`$. This action is unitary, and by Schur's lemma it has no non-zero invariant vector. Let P = ⟨·,ξ⟩ξ and $`P_0=P-D^{-1}\mathrm{Id}\in W`$; $`\|P_0\|_{HS}^2=1-1/D\ge\frac12`$. By Lemma 4.2 there are v, v′ ∈ 𝒱 such that $`𝗌=\pi_q(v'v^{-1})`$ satisfies $`\|\rho(𝗌)P\rho(𝗌)^{-1}-P\|_{HS}\ge\kappa_0/\sqrt2`$. For unit vectors ζ, ζ′ and the projections P<sub>ζ</sub>, P<sub>ζ′</sub> onto their lines, $`\|P_\zeta-P_{\zeta'}\|_{HS}^2=2-2|\langle\zeta,\zeta'\rangle|^2\le4(1-\mathrm{Re}\langle\zeta,\zeta'\rangle)=2|\zeta-\zeta'|^2`$, and P<sub>ζ′</sub> does not change if ζ′ is multiplied by a phase. With ζ = ρ(𝗌)ξ and $`\zeta'=e^{i(\theta_{v'}-\theta_v)}\xi`$ we get $`|\xi_v-\xi_{v'}|\ge\kappa_0/2`$. In (4.2) the pairs (v,v′) and (v′,v) contribute together at least $`a_va_{v'}\kappa_0^2/4\ge\frac{\kappa_0^2}{4K^2}(\max a)^2\ge\frac{\kappa_0^2}{4K^2|𝒱|^2}(\sum a_v)^2=2\eta_{𝒱}(\sum a_v)^2`$. So $`|\sum a_v\xi_v|\le(1-2\eta_{𝒱})^{1/2}\sum a_v\le(1-\eta_{𝒱})\sum a_v`$. □

**Lemma 4.4.** For all letters a, j the set $`S_{𝒱_{a,j}}`$, 𝒱<sub>a,j</sub> as in (2.3), generates a Zariski dense subgroup of SL<sub>2</sub>.

*Proof.* Let l ≠ ā and choose m ≠ m′ in 𝒜∖{l̄,ȷ̄}, which has at least 2r−2 ≥ 2 elements. Then $`y_l:=(g_lg_{m'})(g_lg_m)^{-1}=g_l\,(g_{m'}g_m^{-1})\,g_l^{-1}\in S_{𝒱_{a,j}}`$. The word $`y=g_{m'}g_{\bar m}`$ is reduced and cyclically reduced since m ≠ m′; and $`g_ly^{\pm k}g_{\bar l}`$, k ≥ 1, is reduced since m, m′ ≠ l̄. So every non-trivial power of y<sub>l</sub> is a reduced word with first letter l. There are 2r−1 ≥ 3 letters l ≠ ā; take two of them, l ≠ l′. If y<sub>l</sub>, y<sub>l′</sub> commuted, they would be powers of one element of the free group F, hence would have equal non-trivial powers, which is impossible because the first letters differ. So $`S_{𝒱_{a,j}}`$ generates a group that contains a non-abelian free group. Proper algebraic subgroups of SL<sub>2</sub> are virtually solvable, so the group is Zariski dense. □

**Definition of q<sub>0</sub>, K, η<sub>0</sub>.**
```math
q_0:=6\prod_{a,j\in𝒜}q_0(S_{𝒱_{a,j}}),\qquad K:=(R_0/d_0)^4e^{8C_1}H_+,\qquad \eta_0:=\min_{a,j}\eta_{𝒱_{a,j}}\in(0,1).\qquad(4.3)
```
They are admissible (η<sub>0</sub> < 1 because κ<sub>0</sub> ≤ 2). For (q,q<sub>0</sub>) = 1 we have π<sub>q</sub>(Γ) = G<sub>q</sub>, so $`[\Gamma:\Gamma(q)]=|G_q|`$.

---

## 5. Bounded frequencies

For E′ ≥ 1 let 𝒞(E′) be the set of pairs (H,h), H ∈ C<sup>1</sup>(I; V), $`h\in C^1(I;(0,\infty))`$, with |H| ≤ h, |H′| ≤ E′h, |h′| ≤ E′h on I. For (H,h) ∈ 𝒞(E′) and x, x′ in one interval I<sub>j</sub>,
```math
h(x')\le e^{E'|x-x'|}h(x),\qquad |H(x)-H(x')|\le E'|x-x'|e^{E'|x-x'|}h(x).\qquad(5.1)
```

**Proposition 5.1.** Let b<sub>0</sub> ≥ 1. There are a<sub>0</sub> ∈ (0,1] with a<sub>0</sub> < δ, ϱ ∈ (0,1) and C, depending only on Γ and b<sub>0</sub>, such that for all q with (q,q<sub>0</sub>) = 1, all finite direct sums (ρ,V) of non-trivial irreducible unitary representations of G<sub>q</sub> (viewed as representations of F through π<sub>q</sub>), ϑ ∈ {0,1}, |σ−δ| ≤ a<sub>0</sub>, |b| ≤ b<sub>0</sub>, H ∈ C<sup>1</sup>(I; V) and n ≥ 0:
```math
\|\widehat{ℒ}_s^nH\|_\infty\le C\varrho^n\|H\|_{C^1}.
```

*Proof.* Let $`E_1=\max(1,4C_3(1+b_0))`$. For n ≥ 3 put $`\delta_n=C_0R_0d_0^{-2}\theta^{n-2}`$. Fix N<sub>1</sub> ≥ 3 with $`C_2\theta^{N_1}\le\frac14`$ and $`(1-\eta_0+E_1\delta_{N_1})e^{E_1\delta_{N_1}}\le1-\eta_0/2`$. Then fix a<sub>0</sub> ∈ (0,1] with a<sub>0</sub> < δ, $`e^{C_1a_0N_1}(1-\eta_0/2)\le1-\eta_0/4`$ and $`e^{C_1a_0N_1}\le\frac32`$. These depend only on Γ, b<sub>0</sub>. Let |σ−δ| ≤ a<sub>0</sub>, |b| ≤ b<sub>0</sub>; then 0 < σ ≤ 2, as required in Lemma 3.2.

*Claim: if (H,h) ∈ 𝒞(E<sub>1</sub>), then $`(\widehat{ℒ}_s^{N_1}H,\ (1-\frac{\eta_0}4)L^{N_1}h)\in𝒞(E_1)`$.*

*Size.* Let x ∈ I<sub>j</sub>. Every w ∈ 𝒲<sub>N<sub>1</sub></sub> with w → j is uniquely w = uv, $`u\in𝒲_{N_1-2}`$ with last letter a, v ∈ 𝒱<sub>a,j</sub>. Fix u, choose v<sub>0</sub> ∈ 𝒱<sub>a,j</sub>, and let y<sub>u</sub> = uv<sub>0</sub>x. For v ∈ 𝒱<sub>a,j</sub> the points uvx and y<sub>u</sub> lie in the same interval at distance ≤ δ<sub>N<sub>1</sub></sub>, by Lemma 2.1(d) for u. By (5.1),
```math
|H(uvx)-H(y_u)|\le E_1\delta_{N_1}e^{E_1\delta_{N_1}}h(uvx),\qquad h(y_u)\le e^{E_1\delta_{N_1}}h(uvx).
```
Moreover
```math
\sum_v\widehat J_{uv,s}(x)U_{uv}(x)^{-1}H(y_u)=\sum_v\kappa(v)\rho(v)^{-1}\bigl[\rho(u)^{-1}H(y_u)\bigr],\qquad \kappa(v)=\varepsilon_{uv}(x)^\vartheta\widehat J_{uv,s}(x).
```
Here $`|\kappa(v)|=\widehat J_{uv,\sigma}(x)=\bigl(J_u(vx)J_v(x)\bigr)^\sigma h_0(uvx)/h_0(x)`$. By Lemma 2.1(a) the factors J<sub>u</sub>(vx), v ∈ 𝒱<sub>a,j</sub>, differ at most by (R<sub>0</sub>/d<sub>0</sub>)<sup>2</sup>, by Lemma 2.1(c) the J<sub>v</sub>(x) differ at most by e<sup>4C<sub>1</sub></sup>, and σ ≤ 2; so max|κ| ≤ K min|κ| with K from (4.3), **whatever u, N<sub>1</sub>, b are**. Lemma 4.3 gives
```math
\Bigl|\sum_v\widehat J_{uv,s}(x)U_{uv}(x)^{-1}H(uvx)\Bigr|\le\bigl[(1-\eta_0)e^{E_1\delta_{N_1}}+E_1\delta_{N_1}e^{E_1\delta_{N_1}}\bigr]\sum_v\widehat J_{uv,\sigma}(x)h(uvx)\le\bigl(1-\tfrac{\eta_0}2\bigr)\sum_v\widehat J_{uv,\sigma}(x)h(uvx).
```
Summing over u and using Lemma 3.2(b), $`|\widehat{ℒ}_s^{N_1}H|\le e^{C_1a_0N_1}(1-\frac{\eta_0}2)L^{N_1}h\le(1-\frac{\eta_0}4)L^{N_1}h`$.

*Derivatives.* By Lemma 3.2(a), $`|(\widehat{ℒ}_s^{N_1}H)'|\le\sum_w\widehat J_{w,\sigma}(x)h(wx)\,[C_3(1+b_0)+C_2\theta^{N_1}E_1]\le\frac32\cdot\frac{E_1}2L^{N_1}h\le E_1(1-\frac{\eta_0}4)L^{N_1}h`$, and likewise $`|(L^{N_1}h)'|\le(C_3+C_2\theta^{N_1}E_1)L^{N_1}h\le E_1L^{N_1}h`$. This proves the claim.

Start with the constant $`h=\|H\|_{C^1}`$; as E<sub>1</sub> ≥ 1, (H,h) ∈ 𝒞(E<sub>1</sub>) (if H = 0 there is nothing to prove). Iterating the claim, $`\|\widehat{ℒ}_s^{kN_1}H\|_\infty\le(1-\eta_0/4)^k\|H\|_{C^1}`$. For n = kN<sub>1</sub>+m, 0 ≤ m < N<sub>1</sub>, use $`\|\widehat{ℒ}_s^m\|_{\infty\to\infty}\le e^{C_1a_0N_1}`$. □

---

## 6. Large frequencies

**Proposition 6.1.** There are admissible b<sub>0</sub> ≥ 1, a<sub>0</sub> ∈ (0,1] with a<sub>0</sub> < δ, ϱ ∈ (0,1) and C such that for **every** finite-dimensional unitary representation (ρ,V) of F, ϑ ∈ {0,1}, |σ−δ| ≤ a<sub>0</sub>, |b| ≥ b<sub>0</sub>, H ∈ C<sup>1</sup>(I; V), n ≥ 0:
```math
\|\widehat{ℒ}_s^nH\|_\infty\le C|b|^{1/2}\varrho^n\|H\|_{C^1}.\qquad(6.1)
```

### 6.1 Choice of constants

For every letter j fix two letters l<sub>1</sub> ≠ l<sub>2</sub> in 𝒜∖{ȷ̄} (they depend on j), and for N ≥ 1 let $`\alpha_{j,k}=g_{l_k}^N\in𝒲_N`$, k = 1, 2. Then α<sub>j,k</sub> → j, $`\zeta_k:=\alpha_{j,k}^{-1}\infty\in I_{\bar l_k}`$, and $`I_{\bar l_1},I_{\bar l_2},I_j`$ are three different intervals. On I<sub>j</sub> let $`\varphi_j=\log J_{\alpha_{j,1}}-\log J_{\alpha_{j,2}}`$. By (2.1)
```math
\varphi_j'(x)=\frac{-2}{x-\zeta_1}+\frac2{x-\zeta_2}=\frac{2(\zeta_2-\zeta_1)}{(x-\zeta_1)(x-\zeta_2)},\qquad m_1\le|\varphi_j'|\le M_1,\quad m_1=\frac{2d_0}{R_0^2},\ M_1=\frac{2R_0}{d_0^2},\qquad(6.2)
```
with constant sign on I<sub>j</sub>, and with bounds independent of N. Now fix, in this order:

* E = max(8C<sub>3</sub>,2); $`\ \epsilon_1=\min(1,1/M_1)`$; $`\ \omega=m_1c_A\epsilon_1/16`$; $`\ \epsilon_2=\min(\epsilon_1,\omega/(M_1+1))`$; $`\ \varsigma_0=\min(\frac1{10},\frac{\omega^2}6)`$;
* N ≥ 1 with C<sub>2</sub>θ<sup>N</sup> ≤ ¼ and $`\varkappa:=EC_2\theta^N\le\min(\frac1{100},\frac{m_1c_A}{40})`$; $`\ \varsigma=\min(\varsigma_0,\frac14\epsilon_2e^{-C_1N})`$;
* b<sub>0</sub> ≥ 1 with $`6\epsilon_1/b_0\le\min(d_1,d_0/2,1)`$ and $`C_3\epsilon_2/b_0\le\frac1{10}`$.

All are admissible. In 6.2 and 6.3 let |σ−δ| ≤ 1, σ > 0, |b| ≥ b<sub>0</sub> and (H,h) ∈ 𝒞(E|b|).

### 6.2 Cancellation between two branches

For x ∈ I<sub>j</sub>, k = 1, 2 and α<sub>k</sub> = α<sub>j,k</sub> let
```math
A_k(x)=\widehat J_{\alpha_k,s}(x)U_{\alpha_k}(x)^{-1}H(\alpha_kx),\qquad a_k(x)=\widehat J_{\alpha_k,\sigma}(x)h(\alpha_kx);\qquad |A_k|\le a_k.
```
Since $`\alpha_k'=J_{\alpha_k}\le C_2\theta^N`$ on I<sub>j</sub>, the functions h∘α<sub>k</sub>, H∘α<sub>k</sub> have derivatives bounded by ϰ|b| h∘α<sub>k</sub>; so for x, x′ ∈ I<sub>j</sub>
```math
h(\alpha_kx')\le e^{\varkappa|b||x-x'|}h(\alpha_kx),\qquad |H(\alpha_kx)-H(\alpha_kx')|\le\varkappa|b||x-x'|e^{\varkappa|b||x-x'|}h(\alpha_kx).\qquad(6.3)
```

**Lemma 6.2.** For every x<sub>0</sub> ∈ Λ∩I<sub>j</sub> there are z ∈ Λ∩I<sub>j</sub> with $`|z-x_0|\le\epsilon_1/|b|`$ and k ∈ {1,2} such that, with {k,k′} = {1,2},
```math
|A_1(x)+A_2(x)|\le a_{k'}(x)+(1-\varsigma_0)a_k(x)\qquad\text{for }|x-z|\le\epsilon_2/|b|.
```

*Proof.* Put z<sub>0</sub> = x<sub>0</sub> and let z<sub>1</sub> ∈ Λ with $`c_A\epsilon_1/|b|\le|z_1-z_0|\le\epsilon_1/|b|`$ (Lemma 2.3(b)). By the choice of b<sub>0</sub>, z<sub>1</sub> and the interval $`B=[z_0-2\epsilon_1/|b|,z_0+2\epsilon_1/|b|]`$ are contained in I<sub>j</sub>, and $`[z_p-\epsilon_2/|b|,z_p+\epsilon_2/|b|]\subset B`$ for p = 0, 1.

*Case 1: $`|H(\alpha_kz_p)|\le\frac34h(\alpha_kz_p)`$ for some k, p.* Take z = z<sub>p</sub>. For $`|x-z|\le\epsilon_2/|b|`$ we have $`\varkappa|b||x-z|\le\frac1{100}`$, so by (6.3) $`|H(\alpha_kx)|\le(\frac34e^{0.01}+0.01e^{0.01})h(\alpha_kx)\le0.9\,h(\alpha_kx)`$. Hence $`|A_k(x)|\le0.9\,a_k(x)\le(1-\varsigma_0)a_k(x)`$.

*Case 2: $`|H(\alpha_kz_p)|>\frac34h(\alpha_kz_p)`$ for all k, p.* For x ∈ B, $`\varkappa|b||x-z_0|\le0.02`$, so by (6.3) $`|H(\alpha_kx)|\ge(\frac34e^{-0.02}-0.02e^{0.02})h(\alpha_kx)\ge0.71\,h(\alpha_kx)`$. Let $`e_k(x)=U_{\alpha_k}(x)^{-1}H(\alpha_kx)/|H(\alpha_kx)|`$. As U<sub>α<sub>k</sub></sub> is constant on I<sub>j</sub> and $`\bigl|\frac u{|u|}-\frac v{|v|}\bigr|\le\frac{2|u-v|}{|u|}`$, (6.3) gives for x, x′ ∈ B (where $`\varkappa|b||x-x'|\le0.04`$)
```math
|e_k(x)-e_k(x')|\le\tfrac{2e^{0.04}}{0.71}\varkappa|b||x-x'|\le3\varkappa|b||x-x'|.\qquad(6.4)
```
On B we have $`A_k=|A_k|e^{ib\log J_{\alpha_k}}e_k`$. Put $`\Delta(x)=|e^{ib\varphi_j(x)}e_1(x)-e_2(x)|`$. Then
```math
|A_1+A_2|^2=(|A_1|+|A_2|)^2-|A_1||A_2|\Delta^2.\qquad(6.5)
```

*Δ(z<sub>p</sub>) ≥ 2ω for p = 0 or p = 1.* Otherwise, by (6.4), $`|e^{ib\varphi_j(z_0)}e_1(z_0)-e^{ib\varphi_j(z_1)}e_1(z_1)|<4\omega+3\varkappa\epsilon_1`$, so $`|e^{ib\varphi_j(z_0)}-e^{ib\varphi_j(z_1)}|<4\omega+6\varkappa\epsilon_1\le4\omega+\frac6{40}m_1c_A\epsilon_1<8\omega`$. But by (6.2) $`m_1c_A\epsilon_1\le|b||\varphi_j(z_0)-\varphi_j(z_1)|\le M_1\epsilon_1\le1`$, and $`|e^{i\tau}-1|=2|\sin(\tau/2)|\ge\frac{|\tau|}2`$ for |τ| ≤ 1; so the left side is $`\ge\frac12m_1c_A\epsilon_1=8\omega`$, a contradiction.

Let z = z<sub>p</sub> with Δ(z) ≥ 2ω, and $`|x-z|\le\epsilon_2/|b|`$. By (6.2) and (6.4) $`|\Delta(x)-\Delta(z)|\le M_1\epsilon_2+6\varkappa\epsilon_2\le(M_1+1)\epsilon_2\le\omega`$, so Δ(x) ≥ ω. Next, $`\log|A_k|=\log\widehat J_{\alpha_k,\sigma}+\log|H\circ\alpha_k|`$ changes between x and z by at most $`C_3\epsilon_2/|b|+0.02\le0.12`$ (Lemma 3.2(a) with b = 0 for the first term, (6.3) and $`|H\circ\alpha_k|\ge0.71\,h\circ\alpha_k`$ for the second). So |A<sub>1</sub>|/|A<sub>2</sub>| changes at most by the factor e<sup>0.24</sup> < 2. Choose k with $`|A_k(z)|\le|A_{k'}(z)|`$; then $`Y:=|A_k(x)|\le2X`$, X := |A<sub>k′</sub>(x)|. By (6.5)
```math
|A_1+A_2|^2\le(X+Y)^2-\omega^2XY,\qquad (X+Y)^2-(X+(1-\varsigma_0)Y)^2=\varsigma_0Y(2X+(2-\varsigma_0)Y)\le6\varsigma_0XY\le\omega^2XY.
```
So $`|A_1+A_2|\le X+(1-\varsigma_0)Y\le a_{k'}+(1-\varsigma_0)a_k`$. □

### 6.3 The modified majorant

**Lemma 6.3.** There are an admissible η<sub>1</sub> ∈ (0,1) and, for (H,h) ∈ 𝒞(E|b|), a function β ∈ C<sup>1</sup>(I) with 1−ς ≤ β ≤ 1, such that
(i) $`\bigl(\widehat{ℒ}_s^NH,\ e^{C_1|\sigma-\delta|N}L^N(\beta h)\bigr)\in𝒞(E|b|)`$; (ii) $`\int(L^N(\beta h))^2d\nu\le(1-\eta_1)\int h^2d\nu`$.

*Proof.* *Construction.* Let {x<sup>m</sup>} be a maximal subset of Λ with mutual distances > 5ϵ<sub>1</sub>/|b|; it is finite. Lemma 6.2 with $`x_0=x^m\in I_{j(m)}`$ gives z<sup>m</sup> and k(m). Let $`W^m=[z^m-\epsilon_2/|b|,z^m+\epsilon_2/|b|]`$; it lies in the interior of I<sub>j(m)</sub>, because $`z^m\in\Lambda\cap I_{j(m)}`$ and $`\epsilon_2/|b|\le\epsilon_1/b_0\le d_1/6`$. Let ½W<sup>m</sup> be the concentric interval of half the length, and $`\alpha^m=\alpha_{j(m),k(m)}`$. As $`|z^m-z^{m'}|>3\epsilon_1/|b|`$ for m ≠ m′, the W<sup>m</sup> are disjoint. The sets α<sup>m</sup> W<sup>m</sup> are disjoint too: for equal (j,k) because α<sub>j,k</sub> is injective, and for different (j,k) because the sets wI<sub>j</sub>, w ∈ 𝒲<sub>N</sub>, w → j, are pairwise disjoint (compare first different letters of the words wg<sub>j</sub>). Let χ<sub>m</sub> ∈ C<sup>1</sup>(ℝ), 0 ≤ χ<sub>m</sub> ≤ 1, χ<sub>m</sub> = 1 on ½W<sup>m</sup>, χ<sub>m</sub> = 0 outside W<sup>m</sup>, $`|\chi_m'|\le4|b|/\epsilon_2`$. Define $`\beta=1-\varsigma\,\chi_m\circ(\alpha^m)^{-1}`$ on α<sup>m</sup> W<sup>m</sup> and β = 1 elsewhere on I. Since $`|((\alpha^m)^{-1})'|\le e^{C_1N}`$ (Lemma 2.1(c)), $`|\beta'|\le\varsigma\frac{4|b|}{\epsilon_2}e^{C_1N}\le|b|`$.

*(i), size.* Let x ∈ I<sub>j</sub>. By the disjointness, β(wx) ≠ 1 with w ∈ 𝒲<sub>N</sub>, w → j is possible only if x ∈ W<sup>m</sup> for some m with j(m) = j, and then only for w = α<sup>m</sup>, with $`\beta(wx)\ge1-\varsigma\ge1-\varsigma_0`$. In that case Lemma 6.2 gives $`|A_1(x)+A_2(x)|\le a_{k'}(x)+\beta(\alpha^mx)a_{k(m)}(x)`$. All other terms are estimated trivially. So always
```math
|\widehat{ℒ}_s^NH(x)|\le\sum_w\widehat J_{w,\sigma}(x)(\beta h)(wx)\le e^{C_1|\sigma-\delta|N}L^N(\beta h)(x).
```
*(i), derivatives.* As $`C_3(1+|b|)\le2C_3|b|\le\frac E4|b|`$ and J<sub>w</sub> ≤ ¼, $`|(\widehat{ℒ}_s^NH)'|\le\sum_w\widehat J_{w,\sigma}(x)h(wx)\bigl[\frac E4|b|+\frac E4|b|\bigr]\le\frac{E|b|}{2(1-\varsigma)}\sum_w\widehat J_{w,\sigma}(x)(\beta h)(wx)\le E|b|e^{C_1|\sigma-\delta|N}L^N(\beta h)(x)`$. Also $`|(\beta h)'|\le|b|h+E|b|\beta h\le2E|b|\beta h`$ (as E ≥ 2, β ≥ 9/10), so $`|(L^N(\beta h))'|\le(C_3+\frac14\cdot2E|b|)L^N(\beta h)\le E|b|L^N(\beta h)`$.

*(ii).* By Cauchy–Schwarz for the averaging operator L<sup>N</sup>, $`(L^N(\beta h))^2\le L^N(\beta^2)\,g`$ with g := L<sup>N</sup>(h<sup>2</sup>). We have L<sup>N</sup>(β<sup>2</sup>) ≤ 1, and on ½W<sup>m</sup>, $`L^N(\beta^2)\le1-\widehat J_{\alpha^m,\delta}\,(1-(1-\varsigma)^2)\le1-\varsigma c_N`$, $`c_N:=e^{-C_1N}/H_+`$. Since $`\int g\,d\nu=\int h^2d\nu`$,
```math
\int(L^N(\beta h))^2d\nu\le\int h^2d\nu-\varsigma c_N\sum_m\int_{\frac12W^m}g\,d\nu.\qquad(6.6)
```
As $`|(h^2)'|\le2E|b|h^2`$, we get $`|g'|\le(C_3+\frac14\cdot2E|b|)g\le E|b|g`$. By maximality Λ is covered by the intervals $`[x^m-5\epsilon_1/|b|,x^m+5\epsilon_1/|b|]`$, hence by $`B^m=[z^m-6\epsilon_1/|b|,z^m+6\epsilon_1/|b|]`$; and $`\Lambda\cap B^m\subset I_{j(m)}`$ by the choice of b<sub>0</sub>. On Λ∩B<sup>m</sup> $`g\le e^{6E\epsilon_1}g(z^m)`$, on ½W<sup>m</sup> $`g\ge e^{-E\epsilon_1}g(z^m)`$, and by Lemma 2.3(a) (z<sup>m</sup> ∈ Λ, radii ≤ 1) $`\nu(B^m)\le H_+C_A^2(12\epsilon_1/\epsilon_2)^\delta\nu(\frac12W^m)`$. So
```math
\int g\,d\nu\le\sum_m\int_{B^m}g\,d\nu\le c_W^{-1}\sum_m\int_{\frac12W^m}g\,d\nu,\qquad c_W^{-1}=e^{7E\epsilon_1}H_+C_A^2(12\epsilon_1/\epsilon_2)^\delta.
```
With (6.6) this gives (ii), $`\eta_1=\varsigma c_Nc_W`$. □

### 6.4 Proof of Proposition 6.1

*L<sup>2</sup> decay.* Choose a<sub>0</sub> ∈ (0,1], a<sub>0</sub> < δ, with $`e^{2C_1a_0N}(1-\eta_1)\le1-\eta_1/2`$. Let |σ−δ| ≤ a<sub>0</sub>, |b| ≥ b<sub>0</sub>. Start with the constant $`h^{(0)}=\|H\|_{C^1}`$ (H ≠ 0); $`(H,h^{(0)})\in𝒞(E|b|)`$. Iterating Lemma 6.3 with $`h^{(k+1)}=e^{C_1|\sigma-\delta|N}L^N(\beta^{(k)}h^{(k)})`$ we get $`|\widehat{ℒ}_s^{kN}H|\le h^{(k)}`$ and $`\int(h^{(k)})^2d\nu\le(1-\eta_1/2)^k\|H\|_{C^1}^2`$. For the remaining m < N steps use $`|\widehat{ℒ}_s^m\Xi|^2\le e^{2C_1a_0m}L^m(|\Xi|^2)`$ for Ξ ∈ C<sup>1</sup>(I; V) (Lemma 3.2(c) and Cauchy–Schwarz) and the invariance of ν. So with $`\varrho_1=(1-\eta_1/2)^{1/(2N)}`$
```math
\|\widehat{ℒ}_s^nH\|_{L^2(\nu)}\le C\varrho_1^n\|H\|_{C^1}\qquad(n\ge0).
```
*From L<sup>2</sup> to the sup norm.* Decrease a<sub>0</sub> so that $`\varrho^2:=e^{2C_1a_0}\max(\varrho_1,\theta_2^{1/2})<1`$. Let n = n<sub>1</sub>+n<sub>2</sub>, n<sub>2</sub> = ⌊n/2⌋, and $`\Xi=\widehat{ℒ}_s^{n_2}H`$. By Lemma 3.2(c), $`\|\Xi\|_\infty\le e^{C_1a_0n_2}\|H\|_\infty`$ and $`\|\Xi'\|_\infty\le C|b|e^{C_1a_0n_2}\|H\|_{C^1}`$; so $`\||\Xi|^2\|_\infty+\mathrm{Lip}(|\Xi|^2)\le C|b|e^{2C_1a_0n_2}\|H\|_{C^1}^2`$. By Lemma 3.2(c), Cauchy–Schwarz for L<sup>n<sub>1</sub></sup> and Lemma 3.3,
```math
|\widehat{ℒ}_s^nH|^2\le e^{2C_1a_0n_1}L^{n_1}(|\Xi|^2)\le e^{2C_1a_0n_1}\bigl[\nu(|\Xi|^2)+C\theta_2^{n_1}|b|e^{2C_1a_0n_2}\|H\|_{C^1}^2\bigr]\le C|b|e^{2C_1a_0n}\bigl(\varrho_1^{2n_2}+\theta_2^{n_1}\bigr)\|H\|_{C^1}^2.
```
The right side is $`\le C|b|\varrho^{2n}\|H\|_{C^1}^2`$. □

### 6.5 Summary

**From now on b<sub>0</sub> is the constant of Proposition 6.1** (whose choice did not use Section 5), and Proposition 5.1 is used with this b<sub>0</sub>; so its constants are admissible. Take the smaller a<sub>0</sub> and the larger ϱ, C of the two propositions. As $`ℒ_s=h_0\widehat{ℒ}_sh_0^{-1}`$ and $`h_0^{\pm1}\in C^1(I)`$, we obtain:

**Corollary 6.4.** There are admissible a<sub>0</sub> ∈ (0,1] with a<sub>0</sub> < δ, ϱ ∈ (0,1), C such that for |σ−δ| ≤ a<sub>0</sub>, n ≥ 0, A ∈ C<sup>1</sup>(I; V)
```math
\|ℒ_s^nA\|_\infty\le C(1+|b|)^{1/2}\varrho^n\|A\|_{C^1}\qquad(6.7)
```
in each of the following cases:
**(T)** (q,q<sub>0</sub>) = 1, V is a finite direct sum of non-trivial irreducible representations of G<sub>q</sub>, ϑ ∈ {0,1}, and b ∈ ℝ is arbitrary;
**(U)** the untwisted case, |b| ≥ b<sub>0</sub>.

---

## 7. The untwisted operator near s = δ; the BMS mass

In this section ℒ<sub>s</sub>, ℒ̂<sub>s</sub> are untwisted, acting on $`C^1(I)=C^1(I;ℂ)`$; they are entire in s as bounded operators. For x ∈ Λ∩I<sub>i</sub> let
```math
\tau_0(x)=\log J_{g_i^{-1}}(x)=-\log J_{g_i}(g_i^{-1}x),\qquad \kappa_\ast:=\int_\Lambda\tau_0h_0\,d\mu.
```
τ<sub>0</sub> is continuous on Λ (g<sub>i</sub> ∞ ∉ Λ). Let 𝖳: Λ → Λ, 𝖳x = g<sub>i</sub><sup>−1</sup>x on Λ∩I<sub>i</sub>. If x ∈ Λ<sub>w</sub>, w ∈ 𝒲<sub>n</sub>, the chain rule and Lemma 2.1(b) give
```math
\sum_{k< n}\tau_0(𝖳^kx)=-\log J_w(w^{-1}x)\ge n\log(1/\theta)-\log C_2.\qquad(7.1)
```
As L(f∘𝖳) = f on Λ, ν is 𝖳-invariant, and (7.1) gives $`\nu(\tau_0)\ge\log(1/\theta)>0`$; so $`\kappa_\ast=\mu(h_0)\nu(\tau_0)>0`$.

**Lemma 7.1.** If b ∈ ℝ, |ζ| = 1, 0 ≠ f ∈ C<sup>1</sup>(I) and $`\widehat{ℒ}_{\delta+ib}f=\zeta f`$, then b = 0.

*Proof.* $`|f|\le L^n|f|\to\nu(|f|)`$ by Lemma 3.3 (|f| is Lipschitz). So |f| ≤ ν(|f|) =: m on I; hence m > 0 and, by continuity, |f| = m on Λ = supp ν. For x ∈ Λ∩I<sub>j</sub> and n ≥ 1, $`\zeta^nf(x)=\sum_w\widehat J_{w,\delta}(x)J_w(x)^{ib}f(wx)`$ is a convex combination of numbers of modulus m and has modulus m; so $`J_w(x)^{ib}f(wx)=\zeta^nf(x)`$ for all w ∈ 𝒲<sub>n</sub>, w → j. Take l<sub>1</sub> ≠ l<sub>2</sub> in 𝒜∖{ȷ̄}, $`w=g_{l_k}^n`$, and x, x′ ∈ Λ∩I<sub>j</sub>, and divide the two identities. By Lemma 2.1(d) |wx−wx′| → 0 as n → ∞, so $`f(wx)/f(wx')\to1`$; and w<sup>−1</sup>∞ → ξ<sub>k</sub>, the repelling fixed point of g<sub>l<sub>k</sub></sub>, which lies in I<sub>l̄<sub>k</sub></sub>. With (2.1) this gives $`\frac{f(x)}{f(x')}=\bigl|\frac{x'-\xi_k}{x-\xi_k}\bigr|^{2ib}`$ for k = 1, 2. Hence $`2b(\Theta(x)-\Theta(x'))\in2\piℤ`$ for $`\Theta(x)=\log\bigl|\frac{x-\xi_2}{x-\xi_1}\bigr|`$ and all x, x′ ∈ Λ∩I<sub>j</sub>. Θ is continuous and strictly monotone on I<sub>j</sub> (compare (6.2)), and Λ has no isolated points; letting x′ → x, x′ ≠ x, we get b = 0. □

**Proposition 7.2.** There is an admissible a<sub>1</sub> ∈ (0,1] such that $`s\mapsto(1-ℒ_s)^{-1}`$, with values in the bounded operators on C<sup>1</sup>(I), is meromorphic in a neighbourhood of $`\{|\sigma-\delta|\le a_1,\ |b|\le b_0\}`$ and has there exactly one pole, s = δ. This pole is simple, with residue $`A\mapsto\kappa_\ast^{-1}\mu(A)h_0`$.

*Proof.* It suffices to treat ℒ̂<sub>s</sub>. *Quasi-compactness.* Choose x<sub>j</sub> ∈ I<sub>j</sub> and let $`K_{n,s}f(x)=\sum_{w\in𝒲_n,w\to j}\widehat J_{w,s}(x)f(wx_j)`$ for x ∈ I<sub>j</sub>. Since $`|f(wx)-f(wx_j)|\le C_2\theta^nR_0\|f'\|_\infty`$, Lemma 3.2 gives $`\|\widehat{ℒ}_s^n-K_{n,s}\|_{C^1\to C^1}\le C(1+|b|)\theta^ne^{C_1|\sigma-\delta|n}`$. Let a′ ∈ (0,1] with a′ < δ, $`C_1a'\le\frac12\log(1/\theta)`$, let $`𝒟=\{|\sigma-\delta|<a',|b|<b_0+1\}`$, and fix n<sub>0</sub> ≥ 1 such that for n = n<sub>0</sub> this norm is ≤ ½ on 𝒟. With $`ℰ_s=\widehat{ℒ}_s^{n_0}-K_{n_0,s}`$ we have $`1-\widehat{ℒ}_s^{n_0}=(1-ℰ_s)\bigl(1-(1-ℰ_s)^{-1}K_{n_0,s}\bigr)`$ on 𝒟, and (1−ℰ<sub>s</sub>)<sup>−1</sup> is holomorphic there.

*Finite rank.* $`K_{n_0,s}f=\sum_kf(wx_j)\,𝖺_{k,s}`$ is a finite sum over the pairs k = (w,j), w ∈ 𝒲<sub>n<sub>0</sub></sub>, w → j, where $`𝖺_{k,s}\in C^1(I)`$ equals Ĵ<sub>w,s</sub> on I<sub>j</sub> and 0 on the other intervals; it is entire in s. Write $`𝖾_k(f)=f(wx_j)`$ for k = (w,j) and $`𝖻_{k,s}=(1-ℰ_s)^{-1}𝖺_{k,s}`$. The equation $`f-(1-ℰ_s)^{-1}K_{n_0,s}f=g`$ means $`f=g+\sum_ky_k𝖻_{k,s}`$ with y<sub>k</sub> = 𝖾<sub>k</sub>(f), and is therefore equivalent to the linear system $`y_l-\sum_k𝖾_l(𝖻_{k,s})y_k=𝖾_l(g)`$ for the numbers y<sub>k</sub>. Let 𝖣(s) be its determinant, a holomorphic function on 𝒟. Where 𝖣(s) ≠ 0, $`1-\widehat{ℒ}_s^{n_0}`$ is invertible and Cramer's rule gives the inverse; where 𝖣(s) = 0, $`\ker(1-\widehat{ℒ}_s^{n_0})`$ is non-zero and contained in the span of the 𝖻<sub>k,s</sub>. For σ > δ we have $`\widehat J_{w,\sigma}\le(C_2\theta^m)^{\sigma-\delta}\widehat J_{w,\delta}`$ for w ∈ 𝒲<sub>m</sub>, hence $`\|\widehat{ℒ}_s^m\|_{C^1\to C^1}\to0`$ as m → ∞ by Lemma 3.2(a), and 1−ℒ̂<sub>s</sub>, $`1-\widehat{ℒ}_s^{n_0}`$ are invertible; so 𝖣 ≢ 0. Hence $`(1-\widehat{ℒ}_s^{n_0})^{-1}`$ and $`(1-\widehat{ℒ}_s)^{-1}=(1-\widehat{ℒ}_s^{n_0})^{-1}(1+\widehat{ℒ}_s+\dots+\widehat{ℒ}_s^{n_0-1})`$ are meromorphic on 𝒟, with poles only where $`\ker(1-\widehat{ℒ}_s^{n_0})\ne0`$, and without poles for σ > δ. If s = δ+ib, b ≠ 0, were a pole, the finite-dimensional space $`\ker(1-\widehat{ℒ}_s^{n_0})\ne0`$, which is ℒ̂<sub>s</sub>-invariant, would contain an eigenvector of ℒ̂<sub>s</sub> with an eigenvalue ζ, ζ<sup>n<sub>0</sub></sup> = 1, against Lemma 7.1.

*Near δ.* By Lemmas 3.2(c) and 3.3, $`\|L^nf-\nu(f)\|_{C^1}\le C\theta_3^n\|f\|_{C^1}`$ with some admissible θ<sub>3</sub> < 1 (write $`L^n=L^{n'}L^{n''}`$, n′ = ⌈n/2⌉, and apply the derivative bound to L<sup>n″</sup> f − ν(f)). So L = 1⊗ν+𝒬 with $`(1\otimes\nu)𝒬=𝒬(1\otimes\nu)=0`$ and spectral radius of 𝒬 < 1, where (1⊗ν)f = ν(f)1: 1 is an isolated simple eigenvalue of L with spectral projection 1⊗ν. By (Q4), for s near δ, $`(1-\widehat{ℒ}_s)^{-1}=(1-\ell(s))^{-1}\Pi_s+(\text{holomorphic})`$, with ℓ, Π holomorphic, ℓ(δ) = 1, Π<sub>δ</sub> = 1⊗ν, and $`\ell'(\delta)=\nu\bigl((\partial_s\widehat{ℒ}_s)_{s=\delta}1\bigr)=\nu\bigl(\sum_i\widehat J_{g_i,\delta}\log J_{g_i}\bigr)=-\nu(L\tau_0)=-\nu(\tau_0)\neq0`$. So δ is a simple pole with residue f ↦ ν(f)/ν(τ<sub>0</sub>); conjugating with h<sub>0</sub>, the residue of (1−ℒ<sub>s</sub>)<sup>−1</sup> is $`A\mapsto h_0\,\nu(A/h_0)/\nu(\tau_0)=h_0\,\mu(A)/\kappa_\ast`$.

*Choice of a<sub>1</sub>.* The poles in $`\{|\sigma-\delta|\le a'/2,|b|\le b_0+\frac12\}`$ are finite in number, and all except δ have σ < δ. So a small a<sub>1</sub> works; it depends only on Γ. □

**Lemma 7.3.** $`m^{BMS}(\Gamma\backslash G)=\kappa_\ast`$. Hence $`m_q^{BMS}(\Gamma(q)\backslash G)=|G_q|\kappa_\ast`$ for (q,q<sub>0</sub>) = 1.

*Proof.* The second claim follows from the first, since Γ(q)\\G → Γ\\G has $`[\Gamma:\Gamma(q)]=|G_q|`$ sheets and m<sub>q</sub> is the lift of m. Work in PSL<sub>2</sub>(ℝ) with coordinates $`(x,y,s)=(g^+,g^-,s(g))`$; m̃<sup>BMS</sup> lives on {x ≠ y ∈ Λ}. From $`c(\gamma g)=(c_\gamma x+d_\gamma)c(g)`$, $`d(\gamma g)=(c_\gamma y+d_\gamma)d(g)`$ we get $`s(\gamma g)=s(g)-\frac12\log J_\gamma(x)+\frac12\log J_\gamma(y)`$.

Let $`ℰ=\{(x,y)\in\Lambda^2:\ x,y\text{ in different intervals }I_i\}`$ and $`dm_2=|x-y|^{-2\delta}d\mu(x)d\mu(y)`$ on ℰ, a finite measure. For (x,y) ∈ ℰ, x ∈ I<sub>i</sub>, let $`𝒯(x,y)=(g_i^{-1}x,g_i^{-1}y)`$. As $`g_i^{-1}x\in\Lambda\setminus I_{\bar\imath}`$ and $`g_i^{-1}y\in g_i^{-1}(\Lambda\setminus I_i)=\Lambda\cap I_{\bar\imath}`$, 𝒯 maps ℰ into itself. It is bijective; its inverse is $`(x',y')\mapsto(g_{\bar k}x',g_{\bar k}y')`$ for y′ ∈ I<sub>k</sub>. By (0.3), (0.4) 𝒯 preserves m<sub>2</sub>.

Let $`\tilde{𝒯}`$ be the map $`(x,y,s)\mapsto g_i^{-1}(x,y,s)`$, x ∈ I<sub>i</sub>, on ℰ×ℝ, i.e. $`\tilde{𝒯}(x,y,s)=(𝒯(x,y),s-\frac12\log J(x)+\frac12\log J(y))`$ with $`J=J_{g_i^{-1}}`$.

*Every Γ̄-orbit in $`\{(x,y,s):x\ne y\in\Lambda\}`$ meets ℰ×ℝ in exactly one $`\tilde{𝒯}`$-orbit.* It meets ℰ×ℝ: take the longest w with x, y ∈ Λ<sub>w</sub> (Λ<sub>e</sub> = Λ) and apply w<sup>−1</sup>. Let $`p=(x,y,s)\inℰ\timesℝ`$ and $`\gamma=g_{i_1}\cdots g_{i_n}`$ (reduced), n ≥ 1, with γp ∈ ℰ×ℝ. If neither x nor y were in I<sub>ı̄<sub>n</sub></sub>, then $`\gamma x,\gamma y\in I_{i_1}`$, a contradiction. If $`x\in I_{\bar\imath_n}`$, then $`g_{i_n}p=\tilde{𝒯}p`$; if $`y\in I_{\bar\imath_n}`$, then $`g_{i_n}p=\tilde{𝒯}^{-1}p`$. By induction on n, $`\gamma p=\tilde{𝒯}^kp`$ for some k ∈ ℤ. As Γ̄ acts freely on PSL<sub>2</sub>(ℝ), a fundamental domain ℱ of $`\langle\tilde{𝒯}\rangle`$ on ℰ×ℝ is a fundamental domain of Γ̄ on $`\{(x,y,s):x\ne y\in\Lambda\}`$. As −e ∈ Γ, ℱ lifted to one sheet of G → PSL<sub>2</sub>(ℝ) is a fundamental domain of Γ in {g ∈ G: g<sup>±</sup> ∈ Λ}. The density in (0.5) is the same on both sheets; so by (0.6) m<sup>BMS</sup>(Γ\\G) is the mass of ℱ for m<sub>2</sub>⊗ds (there is no factor 2).

*A better coordinate.* Let $`𝗎(x,y)=\log|x-y|`$, bounded on ℰ. By (0.3) $`2\,𝗎\circ𝒯=2𝗎+\log J(x)+\log J(y)`$, so $`-\frac12\log J(x)+\frac12\log J(y)=-\tau_0(x)+𝗎\circ𝒯-𝗎`$. With s̃ = s−𝗎(x,y) we get $`\tilde{𝒯}(x,y,\tilde s)=(𝒯(x,y),\tilde s-\tau_0(x))`$. By (7.1) there is n such that $`\tau^{(n)}(x):=\sum_{k<n}\tau_0(𝖳^kx)\ge1`$ on Λ. Along an orbit of $`\tilde{𝒯}^n:(x,y,\tilde s)\mapsto(𝒯^n(x,y),\tilde s-\tau^{(n)}(x))`$ the coordinate s̃ decreases by at least 1 in each step, so exactly one point of the orbit lies in $`\{0\le\tilde s<\tau^{(n)}(x)\}`$. This fundamental domain of $`\langle\tilde{𝒯}^n\rangle`$ has mass $`\int\tau^{(n)}dm_2=n\int\tau_0(x)\,dm_2`$. As $`\langle\tilde{𝒯}\rangle`$ acts freely and $`\langle\tilde{𝒯}^n\rangle`$ has index n in it, the mass for $`\langle\tilde{𝒯}\rangle`$ is $`\int_{ℰ}\tau_0(x)\,dm_2=\int_\Lambda\tau_0h_0\,d\mu=\kappa_\ast`$. □

---

## 8. Dirichlet series

Let (ρ,V), ϑ be as in 3.1 and A, B ∈ C<sup>1</sup>(I; V). Put
```math
𝒵(s;A,B)=\sum_{n\ge1}Z_n(s),\qquad Z_n(s)=\sum_{w\in𝒲_n}\mathrm{sgn}(c_w)^\vartheta|c_w|^{-2s}\bigl\langle\rho(w)^{-1}A(w\infty),B(w^{-1}\infty)\bigr\rangle.
```
Recall w∞, w<sup>−1</sup>∞ ∈ I. By Lemmas 2.1(b), 2.2, $`\sum_{𝒲_n}|c_w|^{-2\sigma}\le C_4(C_0\theta^n)^{\sigma-\delta}`$ for σ > δ; so the series converges absolutely for σ > δ.

**Proposition 8.1.** There are admissible a<sub>2</sub> ∈ (0,1], a<sub>2</sub> < δ, and C such that:

**(T)** In case (T) of Corollary 6.4, ∑<sub>n</sub> Z<sub>n</sub>(s) converges locally uniformly in a neighbourhood of the strip |σ−δ| ≤ a<sub>2</sub>; its sum 𝒵(s; A,B) is holomorphic there, and $`|𝒵(s;A,B)|\le C(1+|b|)^{1/2}\|A\|_{C^1}\|B\|_{C^1}`$ in the strip.

**(U)** In the untwisted case 𝒵(s; A,B) continues meromorphically to a neighbourhood of the strip |σ−δ| ≤ a<sub>2</sub>; its only pole there is s = δ, at most simple, with residue $`\kappa_\ast^{-1}\,\mu(A)\,\overline{\mu(B)}`$; and $`|𝒵(s;A,B)|\le C(1+|b|)^{1/2}\|A\|_{C^1}\|B\|_{C^1}`$ for |σ−δ| ≤ a<sub>2</sub>, |s−δ| ≥ a<sub>2</sub>.

The same holds, with holomorphy resp. meromorphy in s, if A = A<sub>s</sub> and B = B<sub>s</sub> are given for s in a neighbourhood of the strip and depend on s in the following way: A<sub>s</sub>(ξ), ∂<sub>ξ</sub> A<sub>s</sub>(ξ), B<sub>s</sub>(η), ∂<sub>η</sub> B<sub>s</sub>(η) are continuous in all variables, the first two are holomorphic in s, and ⟨v,B<sub>s</sub>(η)⟩, $`\langle v,\partial_\eta B_s(\eta)\rangle`$ are holomorphic in s for every v ∈ V. The residue is then $`\kappa_\ast^{-1}\mu(A_\delta)\overline{\mu(B_\delta)}`$.

*Proof.* *Telescoping.* For v ∈ 𝒲<sub>1</sub> let $`\beta_1(v)=B(v^{-1}\infty)`$; for v ∈ 𝒲<sub>m</sub>, m ≥ 2, let $`\beta_m(v)=B(v^{-1}\infty)-B(v_-^{-1}\infty)`$, where v<sub>−</sub> consists of the last m−1 letters of v = g<sub>i</sub> v<sub>−</sub>. Since $`v^{-1}\infty=v_-^{-1}(g_{\bar\imath}\infty)`$ with $`g_{\bar\imath}\infty\in I_{\bar\imath}`$ in the admissible set of v<sub>−</sub><sup>−1</sup> (as v is reduced), Lemma 2.1(d) gives
```math
|\beta_m(v)|\le C\theta^{m-1}\|B\|_{C^1}\qquad(m\ge1).\qquad(8.1)
```
For w ∈ 𝒲<sub>n</sub>, $`B(w^{-1}\infty)=\sum_{m=1}^n\beta_m(w_{(m)})`$, w<sub>(m)</sub> being the word of the last m letters of w. Fix m and write w = w′v, v = w<sub>(m)</sub> with first letter j, so w′ ∈ 𝒲<sub>n−m</sub>, w′ → j. Then $`c_w=c_{w'}a_v+d_{w'}c_v=c_v(c_{w'}x+d_{w'})`$ with x = v∞ ∈ I<sub>j</sub>. So $`|c_w|^{-2s}=|c_v|^{-2s}J_{w'}(x)^s`$, $`\mathrm{sgn}(c_w)=\mathrm{sgn}(c_v)\varepsilon_{w'}(x)`$, w∞ = w′x, $`\rho(w)^{-1}=\rho(v)^{-1}\rho(w')^{-1}`$. Summing over w′ and comparing with (3.1),
```math
Z_n(s)=\sum_{m=1}^n\sum_{v\in𝒲_m}\mathrm{sgn}(c_v)^\vartheta|c_v|^{-2s}\bigl\langle\rho(v)^{-1}(ℒ_s^{n-m}A)(v\infty),\beta_m(v)\bigr\rangle.\qquad(8.2)
```
By Lemmas 2.1(b),(c) and 2.2, for |σ−δ| ≤ 1,
```math
\sum_{v\in𝒲_m}|c_v|^{-2\sigma}\le Ce^{C_1|\sigma-\delta|m}.\qquad(8.3)
```

*(T).* Let 0 < a ≤ a<sub>0</sub> with $`\varrho_2:=\max(\varrho,\theta e^{C_1a})<1`$ and let |σ−δ| ≤ a. By (6.7), (8.1)–(8.3) $`|Z_n(s)|\le C(1+|b|)^{1/2}\|A\|_{C^1}\|B\|_{C^1}\sum_{m=1}^n\varrho^{n-m}(\theta e^{C_1a})^m\le C(1+|b|)^{1/2}n\varrho_2^n\|A\|_{C^1}\|B\|_{C^1}`$. Each Z<sub>n</sub> is a finite sum of functions holomorphic in s. This gives (T) for every a<sub>2</sub> < a.

*(U).* For σ > δ, summing (8.2) over n (absolutely convergent), with $`ℛ_s=\sum_{k\ge0}ℒ_s^k=(1-ℒ_s)^{-1}`$,
```math
𝒵(s;A,B)=\sum_{m\ge1}\sum_{v\in𝒲_m}|c_v|^{-2s}(ℛ_sA)(v\infty)\,\overline{\beta_m(v)}.\qquad(8.4)
```
Let $`a\le\min(a_0,a_1)`$ with $`\theta e^{C_1a}<1`$, and |σ−δ| ≤ a. For |b| ≥ b<sub>0</sub> the series ∑ℒ<sub>s</sub><sup>k</sup> A converges uniformly and $`\|ℛ_sA\|_\infty\le C(1+|b|)^{1/2}\|A\|_{C^1}`$ by (6.7)(U). For |b| ≤ b<sub>0</sub> Proposition 7.2 applies: ℛ<sub>s</sub>, continued as (1−ℒ<sub>s</sub>)<sup>−1</sup>, is holomorphic for s ≠ δ, and $`ℛ_sA=\kappa_\ast^{-1}(s-\delta)^{-1}\mu(A)h_0+O(\|A\|_{C^1})`$. Proposition 7.2 holds in a neighbourhood of its rectangle, so for some ε′ > 0 both descriptions apply in the two rectangles |σ−δ| < a, $`b_0<|b|<b_0+\varepsilon'`$. They agree there for σ > δ, hence everywhere there by the identity theorem; so ℛ<sub>s</sub> A is one meromorphic function in |σ−δ| < a. By (8.1), (8.3) the series (8.4) converges locally uniformly in s ≠ δ, and after multiplication by s−δ also near δ. This gives the continuation and the bound, for every a<sub>2</sub> < a. The residue at δ is
```math
\kappa_\ast^{-1}\mu(A)\sum_{m\ge1}\sum_{v\in𝒲_m}|c_v|^{-2\delta}h_0(v\infty)\overline{\beta_m(v)}.
```
Let j be the first letter of v. As $`c_{v^{-1}}=-c_v`$ and $`(v^{-1})^{-1}\infty=v\infty\in I_j`$, (2.1) and (0.4) give
```math
|c_v|^{-2\delta}h_0(v\infty)=\int_{\Lambda\setminus I_j}|c_v|^{-2\delta}|\xi-v\infty|^{-2\delta}d\mu(\xi)=\int_{\Lambda\setminus I_j}J_{v^{-1}}^\delta d\mu=\mu(\Lambda_{v^{-1}}),
```
because the last letter of v<sup>−1</sup> is ȷ̄. Let $`S_m=\sum_{p\in𝒲_m}\mu(\Lambda_p)\overline{B(p\infty)}`$, S<sub>0</sub> = 0. For v = g<sub>i</sub> v<sub>−</sub> the words $`v^{-1}=v_-^{-1}g_{\bar\imath}`$ run, for fixed v<sub>−</sub>, through the one-letter extensions of v<sub>−</sub><sup>−1</sup>; so $`\sum_{v\in𝒲_m}\mu(\Lambda_{v^{-1}})\overline{\beta_m(v)}=S_m-S_{m-1}`$ by Lemma 2.2. The double sum equals $`\lim S_m=\int_\Lambda\overline B\,d\mu`$, since p∞ and Λ<sub>p</sub> lie in one interval I<sub>i</sub> and |p∞−ξ| ≤ Cθ<sup>m</sup> for ξ ∈ Λ<sub>p</sub>.

*Dependence of A, B on s.* By Cauchy's formula and joint continuity, $`s\mapsto A_s\in C^1(I;V)`$ is holomorphic, hence so are ℒ<sub>s</sub><sup>k</sup> A<sub>s</sub>, and ℛ<sub>s</sub> A<sub>s</sub> for s ≠ δ. The estimates are uniform for s in compact sets, each term of (8.2), (8.4) is holomorphic (after multiplication by s−δ near δ in case (U)), and the sums converge locally uniformly. □

---

## 9. Unfolding

Let (q,q<sub>0</sub>) = 1, so π<sub>q</sub>(Γ) = G<sub>q</sub>. Let ψ<sub>1</sub>, ψ<sub>2</sub> and Q be as in the Theorem; we regard ψ<sub>i</sub> as left Γ(q)-invariant functions on G.

### 9.1 Vector-valued functions

Fix χ ∈ C<sub>c</sub><sup>∞</sup>(G), χ ≥ 0, with $`\sum_{\gamma\in\Gamma}\chi(\gamma g)=1`$ whenever Γg ∈ Q (take f ∈ C<sub>c</sub><sup>∞</sup>(G), f ≥ 0, such that $`\bar f(g)=\sum_{\gamma\in\Gamma}f(\gamma g)`$ is positive over Q, and χ = fζ/f̄, where $`\zeta\in C_c^\infty(\Gamma\backslash G)`$ equals 1 on Q and has support in {f̄ > 0}); it depends only on Γ and Q. Let 𝒦 = supp χ∪(−supp χ), a compact set. For 𝗀 ∈ G<sub>q</sub> choose γ<sub>𝗀</sub> ∈ Γ with π<sub>q</sub>(γ<sub>𝗀</sub>) = 𝗀 and let
```math
\Phi_i(g)(𝗀)=\chi(g)\psi_i(\gamma_{𝗀}^{-1}g),\qquad \Phi_i\in C_c^1(G;\ell^2(G_q)).\qquad(9.1)
```
This does not depend on the choice of γ<sub>𝗀</sub>, because ψ<sub>i</sub> is Γ(q)-invariant. For γ ∈ Γ write λ(γ) = λ(π<sub>q</sub>(γ)).

**Lemma 9.1.** (a) $`\int_{\Gamma(q)\backslash G}\psi_1(ga_t)\psi_2(g)dg=\sum_{\gamma\in\Gamma}\int_G\langle\lambda(\gamma)^{-1}\Phi_1(\gamma ga_t),\Phi_2(g)\rangle dg`$.
(b) $`m_q^{BR}(\psi_1)=\sum_{𝗀}\tilde m^{BR}(\Phi_1(\cdot)(𝗀))`$ and $`m_q^{BR_\ast}(\psi_2)=\sum_{𝗀}\tilde m^{BR_\ast}(\Phi_2(\cdot)(𝗀))`$.
(c) $`\|\Phi_i\|_{C^1}\le C_Q|G_q|^{1/2}\|\psi_i\|_{C^1}`$.

*Proof.* Let g ∈ G. As ψ<sub>2</sub> vanishes unless Γg ∈ Q, $`\psi_2(g)=\sum_{\gamma\in\Gamma}\chi(\gamma g)\psi_2(g)`$. Write γ = γ<sub>𝗀</sub> γ′, γ′ ∈ Γ(q): $`\chi(\gamma_{𝗀}\gamma'g)\psi_2(g)=\chi(\gamma_{𝗀}\gamma'g)\psi_2(\gamma'g)=\Phi_2(\gamma_{𝗀}\gamma'g)(𝗀)`$. So $`\psi_2(g)=\sum_{𝗀}\sum_{\gamma'\in\Gamma(q)}\Phi_2(\gamma_{𝗀}\gamma'g)(𝗀)`$. With (0.6) and the left invariance of the measures under Γ, $`\int\psi_2f\,dm_q=\sum_{𝗀}\int_G\Phi_2(g)(𝗀)f(\gamma_{𝗀}^{-1}g)\,d\tilde m(g)`$ for Γ(q)-invariant continuous f and each of the four measures. The case f = 1 (and the same for ψ<sub>1</sub>) is (b). For (a) take $`f(g)=\psi_1(ga_t)`$ and m =Haar, and use
```math
\psi_1(\gamma_{𝗀}^{-1}g)=\sum_{\gamma\in\Gamma}\chi(\gamma g)\psi_1\bigl((\gamma\gamma_{𝗀})^{-1}\gamma g\bigr)=\sum_{\gamma\in\Gamma}\Phi_1(\gamma g)(\pi_q(\gamma)𝗀)=\sum_{\gamma\in\Gamma}\bigl(\lambda(\gamma)^{-1}\Phi_1(\gamma g)\bigr)(𝗀).
```
(For fixed t only finitely many γ contribute.) (c) is clear from (9.1), since left translations do not change C<sup>1</sup> norms. □

### 9.2 Splitting; odd functions

Let V be one of ℂ1, V<sub>0</sub>, V<sub>1</sub> in (4.1), ϑ = 0 for ℂ1, V<sub>0</sub> and ϑ = 1 for V<sub>1</sub>, and let Φ<sub>i</sub><sup>V</sup> be the orthogonal projection of Φ<sub>i</sub> to V. The integral in Lemma 9.1(a) is the sum of the three expressions ℐ<sub>V</sub>(t) formed with Φ<sub>1</sub><sup>V</sup>, Φ<sub>2</sub><sup>V</sup>. If ψ<sub>i</sub> is odd, $`\psi_i(-g)=-\psi_i(g)`$, then $`\Phi_i(g)(-𝗀)=-\Phi_i(g)(𝗀)`$, so Φ<sub>i</sub> takes values in V<sub>1</sub>; if ψ<sub>i</sub> is even, Φ<sub>i</sub> takes values in ℂ1⊕V<sub>0</sub>. A general ψ<sub>i</sub> has both parts; nothing has to be assumed.

Since Γ = F×{±e} and λ(−e) = (−1)<sup>ϑ</sup> on V, with
```math
\Phi_1^\sharp(g)=\Phi_1^V(g)+(-1)^\vartheta\Phi_1^V(-g),\qquad \Phi_1^\sharp(-g)=(-1)^\vartheta\Phi_1^\sharp(g),\qquad(9.2)
```
we have
```math
ℐ_V(t)=\sum_{w\in F}F_t(w),\qquad F_t(w)=\int_G\langle\lambda(w)^{-1}\Phi_1^\sharp(wga_t),\Phi_2^V(g)\rangle\,dg.\qquad(9.3)
```

### 9.3 The integrals F<sub>t</sub>(w)

**Lemma 9.2.** There are t<sub>Q</sub> ≥ 1, c<sub>Q</sub> ∈ (0,1), C<sub>Q</sub> ≥ 1, depending only on Γ and 𝒦, such that: if t ≥ t<sub>Q</sub>, w ∈ F, g ∈ 𝒦 and k = wga<sub>t</sub> ∈ 𝒦, then w ≠ e, |c(g)| ≥ c<sub>Q</sub>, |d(k)| ≥ c<sub>Q</sub> and $`C_Q^{-1}e^{t/2}\le|c_w|\le C_Qe^{t/2}`$. Moreover |c(g)| ≥ c<sub>Q</sub> for g ∈ 𝒦 with g<sup>+</sup> ∈ Λ, and |d(k)| ≥ c<sub>Q</sub> for k ∈ 𝒦 with k<sup>−</sup> ∈ Λ.

*Proof.* The last sentence holds by compactness, since ∞ ∉ Λ. Let ‖·‖ be the maximum norm of the entries. For w ≠ e: a<sub>w</sub> = c<sub>w</sub>·w∞, $`d_w=-c_w\cdot w^{-1}\infty`$, $`b_w=(a_wd_w-1)/c_w`$, w<sup>±1</sup> ∞ ∈ I and $`|c_w|^2\ge C_0^{-1}`$; so $`|c_w|\le\|w\|\le C|c_w|`$. From $`w=ka_{-t}g^{-1}`$ and $`a_{-t}=k^{-1}wg`$ we get $`C_Q^{-1}e^{t/2}\le\|w\|\le C_Qe^{t/2}`$. So w ≠ e for t ≥ t<sub>Q</sub>, and |c<sub>w</sub>| is as claimed. Finally $`c_w=c(k)d(g)e^{-t/2}-d(k)c(g)e^{t/2}`$, so $`|d(k)||c(g)|\ge C_Q^{-1}-C_Qe^{-t}`$, while $`|d(k)|,|c(g)|\le C_Q`$. □

Let χ<sub>∗</sub> ∈ C<sup>∞</sup>(ℝ) be even, 0 ≤ χ<sub>∗</sub> ≤ 1, χ<sub>∗</sub>(u) = 0 for |u| ≤ c<sub>Q</sub>/2, χ<sub>∗</sub>(u) = 1 for |u| ≥ c<sub>Q</sub>. In the charts (0.7) let
```math
\Psi_2(x,c,d)=\chi_\ast(c)\Phi_2^V(g_{x,c,d}),\qquad \Psi_1[y,c,d]=\chi_\ast(d)\Phi_1^\sharp(g^{[y,c,d]}),
```
extended by 0. As 𝒦 is compact, these are C<sup>1</sup> functions on ℝ<sup>3</sup> with supports in $`\{|x|,|d|\le C_Q,\ c_Q/2\le|c|\le C_Q\}`$ resp. $`\{|y|,|c|\le C_Q,\ c_Q/2\le|d|\le C_Q\}`$, and $`\|\Psi_i\|_{C^1(ℝ^3)}\le C_Q\|\Phi_i^V\|_{C^1}`$. As $`-g^{[y,c,d]}=g^{[y,-c,-d]}`$, (9.2) gives $`\Psi_1[y,-c,-d]=(-1)^\vartheta\Psi_1[y,c,d]`$. Put
```math
P(\xi,D)=\int_{ℝ}\Psi_1[\xi,u,D]\,du,\quad R(\eta,c)=\int_{ℝ}\Psi_2(\eta,c,d)\,dd,\quad R^\sharp(\eta,c)=(-1)^\vartheta R(\eta,c)+R(\eta,-c)\ (c>0).\qquad(9.4)
```
So $`P,R\in C_c^1(ℝ^2;V)`$, P(ξ,D) = 0 unless $`c_Q/2\le|D|\le C_Q`$, R(η,c) = 0 unless $`c_Q/2\le|c|\le C_Q`$, and
```math
\|P\|_{C^1}\le C_Q\|\Phi_1^V\|_{C^1},\quad\|R\|_{C^1}\le C_Q\|\Phi_2^V\|_{C^1},\quad P(\xi,-D)=(-1)^\vartheta P(\xi,D).\qquad(9.5)
```

**Proposition 9.3.** For t ≥ t<sub>Q</sub>,
```math
ℐ_V(t)=\frac2{\pi^2}\sum_{w\in F\setminus e}\frac{\mathrm{sgn}(c_w)^\vartheta}{|c_w|e^{t/2}}\int_0^\infty\Bigl\langle\lambda(w)^{-1}P\bigl(w\infty,\tfrac{|c_w|}{e^{t/2}c}\bigr),R^\sharp(w^{-1}\infty,c)\Bigr\rangle\frac{dc}c+O_Q\bigl((1+t)e^{(\delta-2)t}\|\Phi_1^V\|_{C^1}\|\Phi_2^V\|_{C^1}\bigr).
```

*Proof.* By Lemma 9.2, F<sub>t</sub>(e) = 0, and for w ≠ e the factors χ<sub>∗</sub>(c(g)), χ<sub>∗</sub>(d(k)), k = wga<sub>t</sub>, may be inserted into (9.3) without changing it. By (0.8), with g = g<sub>x,c,d</sub>,
```math
F_t(w)=\tfrac2{\pi^2}\int_{ℝ^3}\bigl\langle\lambda(w)^{-1}\Psi_1[k^-,c(k),d(k)],\Psi_2(x,c,d)\bigr\rangle\,dx\,dc\,dd.
```
The second row of wg is $`\bigl((c_wx+d_w)c,\ (c_wx+d_w)d-c_w/c\bigr)`$. So, writing u = c(k),
```math
u=(c_wx+d_w)c\,e^{t/2},\qquad d(k)=e^{-t}\frac{ud}c-e^{-t/2}\frac{c_w}c,\qquad k^-=w\infty-\frac{e^{-t/2}d}{c_wd(k)};\qquad(9.6)
```
the last identity holds because $`w\infty-w(b/d)=\frac{d}{c_w(c_wb+d_wd)}`$ for g = (a,b; c,d) and $`c_wb+d_wd=e^{t/2}d(k)`$. As $`c_wx+d_w=c_w(x-w^{-1}\infty)`$, we may replace the variable x by u: $`x=w^{-1}\infty+\frac u{c_wce^{t/2}}`$, $`dx=\frac{du}{|c_w||c|e^{t/2}}`$. Hence
```math
F_t(w)=\frac2{\pi^2}\frac1{|c_w|e^{t/2}}\int_{ℝ^3}\bigl\langle\lambda(w)^{-1}\Psi_1[k^-,u,d(k)],\Psi_2(x,c,d)\bigr\rangle\,du\,\frac{dc}{|c|}\,dd.\qquad(9.7)
```
Put $`D=-e^{-t/2}c_w/c`$. There is C<sub>Q</sub>′ such that both F<sub>t</sub>(w) (Lemma 9.2) and the function $`\Psi_1[w\infty,u,D]\otimes\Psi_2(w^{-1}\infty,c,d)`$ (supports) vanish unless $`C_Q'^{-1}\le|c_w|e^{-t/2}\le C_Q'`$. For such w consider the region |u|, |d| ≤ C<sub>Q</sub>, $`c_Q/2\le|c|\le C_Q`$, outside of which both integrands vanish. There $`|x-w^{-1}\infty|\le C_Qe^{-t}`$ and $`|d(k)-D|\le C_Qe^{-t}`$. If |d(k)| ≥ c<sub>Q</sub>/2, then also $`|k^--w\infty|\le C_Qe^{-t}`$; if |d(k)| < c<sub>Q</sub>/2, then $`\Psi_1[k^-,u,d(k)]=0=\Psi_1[w\infty,u,d(k)]`$. In both cases $`|\Psi_1[k^-,u,d(k)]-\Psi_1[w\infty,u,D]|\le C_Qe^{-t}\|\Psi_1\|_{C^1}`$. So
```math
F_t(w)=\frac2{\pi^2}\frac1{|c_w|e^{t/2}}\Bigl[\int_{ℝ}\bigl\langle\lambda(w)^{-1}P(w\infty,-e^{-t/2}c_w/c),R(w^{-1}\infty,c)\bigr\rangle\frac{dc}{|c|}+O_Q\bigl(e^{-t}\|\Phi_1^V\|_{C^1}\|\Phi_2^V\|_{C^1}\bigr)\Bigr].\qquad(9.8)
```
By Lemma 2.2 there are at most $`C_Q(1+t)e^{\delta t}`$ words with $`C_Q'^{-1}\le|c_w|e^{-t/2}\le C_Q'`$, and for them $`(|c_w|e^{t/2})^{-1}\le C_Qe^{-t}`$; this gives the error term.

*Signs.* Let $`X=e^{-t/2}|c_w|`$, ς<sub>w</sub> = sgn(c<sub>w</sub>). By (9.5) $`P(\xi,\varsigma_wD')=\varsigma_w^\vartheta P(\xi,D')`$. For c > 0 the integrand contains $`P(w\infty,-\varsigma_wX/c)=(-1)^\vartheta\varsigma_w^\vartheta P(w\infty,X/c)`$; for c = −c′ < 0 it contains $`P(w\infty,\varsigma_wX/c')=\varsigma_w^\vartheta P(w\infty,X/c')`$. So the integral over ℝ equals $`\varsigma_w^\vartheta\int_0^\infty\langle\lambda(w)^{-1}P(w\infty,X/c),R^\sharp(w^{-1}\infty,c)\rangle\frac{dc}c`$. □

---

## 10. End of the proof

Let t ≥ t<sub>Q</sub>, $`V\in\{ℂ1,V_0,V_1\}`$, and abbreviate $`𝒩=\|\Phi_1^V\|_{C^1}\|\Phi_2^V\|_{C^1}`$.

### 10.1 Mollification and Mellin inversion

Let $`\phi\in C_c^\infty((-1,1))`$, ϕ ≥ 0, ∫ϕ = 1, and for $`0<\varepsilon\le\varepsilon_Q:=c_Q/8`$ let $`P_\varepsilon(\xi,D)=\int P(\xi,D-\varepsilon u)\phi(u)du`$. Only the variable D is mollified. Then P<sub>ε</sub>(ξ,D) = 0 unless $`c_Q/4\le|D|\le C_Q`$, and
```math
|P_\varepsilon-P|\le\varepsilon\|P\|_{C^1},\qquad |\partial_D^kP_\varepsilon|+|\partial_D^k\partial_\xi P_\varepsilon|\le C\varepsilon^{-k}\|P\|_{C^1}\quad(k=0,1,2).\qquad(10.1)
```
Let S<sub>t</sub> be the main sum in Proposition 9.3 (with the factor 2/π<sup>2</sup>) with P replaced by P<sub>ε</sub>. Only w with $`|c_w|\asymp_Qe^{t/2}`$ contribute, so by Lemma 2.2
```math
ℐ_V(t)=S_t+O_Q\bigl((1+t)(e^{(\delta-2)t}+\varepsilon e^{(\delta-1)t})𝒩\bigr).\qquad(10.2)
```
For s ∈ ℂ, ξ, η ∈ I let
```math
A_s(\xi)=\int_0^\infty P_\varepsilon(\xi,D)D^{2s-2}dD,\qquad B_s(\eta)=\int_0^\infty R^\sharp(\eta,c)c^{2\bar s-2}dc.
```
A<sub>s</sub> is entire in s, and so is ⟨v,B<sub>s</sub>⟩ for every v ∈ V; the same holds for the first derivatives in ξ, η. So A<sub>s</sub>, B<sub>s</sub> are admitted in Proposition 8.1. For |σ−δ| ≤ 1
```math
\|A_s\|_{C^1}\le C_Q\,\varepsilon^{-2}(1+|b|)^{-2}\|P\|_{C^1},\qquad \|B_s\|_{C^1}\le C_Q\|R\|_{C^1}.\qquad(10.3)
```
(For |b| ≥ 1 integrate by parts twice in D, which produces the factor 1/((2s−1)2s); for |b| ≤ 1 estimate trivially.)

Mellin inversion for $`D\mapsto D^{-1}P_\varepsilon(\xi,D)`$ on (0,∞), whose Mellin transform at 2s is A<sub>s</sub>(ξ), gives $`D^{-1}P_\varepsilon(\xi,D)=\frac1{\pi i}\int_{(\sigma)}A_s(\xi)D^{-2s}ds`$. With D = X/c, $`X=e^{-t/2}|c_w|`$, we get for every unitary T on V
```math
X^{-1}\int_0^\infty\langle TP_\varepsilon(\xi,X/c),R^\sharp(\eta,c)\rangle\frac{dc}c=\int_0^\infty\Bigl\langle T\tfrac cXP_\varepsilon(\xi,\tfrac Xc),R^\sharp(\eta,c)\Bigr\rangle\frac{dc}{c^2}=\frac1{\pi i}\int_{(\sigma)}X^{-2s}\langle TA_s(\xi),B_s(\eta)\rangle ds.\qquad(10.4)
```
As $`(|c_w|e^{t/2})^{-1}=e^{-t}X^{-1}`$ and $`X^{-2s}=e^{st}|c_w|^{-2s}`$, summing over w ≠ e on the line σ = δ+a<sub>2</sub> (absolutely convergent by (10.3) and Section 8),
```math
S_t=\frac2{\pi^2}\,e^{-t}\,\frac1{\pi i}\int_{(\delta+a_2)}e^{st}\,𝒵(s;A_s,B_s)\,ds.\qquad(10.5)
```
Here 𝒵 is formed with ρ = λ|<sub>V</sub> and the parity ϑ of V: case (T) for V = V<sub>0</sub>, V<sub>1</sub> by 4.1, and the untwisted case (U) for V = ℂ1.

### 10.2 Shifting the contour

By Proposition 8.1 and (10.3), $`|𝒵(s;A_s,B_s)|\le C_Q\varepsilon^{-2}(1+|b|)^{-3/2}𝒩`$ for |σ−δ| ≤ a<sub>2</sub>, |s−δ| ≥ a<sub>2</sub>. So we may move the line of integration to σ = δ−a<sub>2</sub>, and
```math
S_t=ℳ_V+O_Q\bigl(\varepsilon^{-2}e^{(\delta-a_2-1)t}𝒩\bigr),\qquad(10.6)
```
where ℳ<sub>V</sub> = 0 for V = V<sub>0</sub>, V<sub>1</sub>, and for V = ℂ1 the pole at s = δ gives
```math
ℳ_{ℂ1}=\frac2{\pi^2}e^{-t}\cdot2e^{\delta t}\cdot\frac{\langle\mu(A_\delta),\mu(B_\delta)\rangle}{\kappa_\ast}=\frac4{\pi^2\kappa_\ast}e^{(\delta-1)t}\langle\mu(A_\delta),\mu(B_\delta)\rangle.
```

### 10.3 The main term

Let V = ℂ1 and identify it with ℂ by the unit vector $`|G_q|^{-1/2}1`$; then Φ<sub>i</sub><sup>V</sup> becomes the real function $`\bar\Phi_i=|G_q|^{-1/2}\sum_{𝗀}\Phi_i(\cdot)(𝗀)`$, and ϑ = 0. By (9.4), (9.2), $`-g^{[\xi,u,D]}=g^{[\xi,-u,-D]}`$ and (0.8),
```math
\int_\Lambda\int_0^\infty P(\xi,D)D^{2\delta-2}dD\,d\mu(\xi)=\int_\Lambda\int_{ℝ}\int_{ℝ}\chi_\ast(D)\bar\Phi_1(g^{[\xi,u,D]})|D|^{2\delta-2}du\,dD\,d\mu(\xi)=\frac\pi2\,\tilde m^{BR}(\bar\Phi_1);
```
here χ<sub>∗</sub>(D) can be dropped by the last sentence of Lemma 9.2. In the same way $`\mu(B_\delta)=\int_\Lambda\int_{ℝ\setminus0}R(\eta,c)|c|^{2\delta-2}dc\,d\mu(\eta)=\frac\pi2\tilde m^{BR_\ast}(\bar\Phi_2)`$. By (10.1) μ(A<sub>δ</sub>) differs from the first integral by $`O_Q(\varepsilon\|P\|_{C^1})`$. With Lemma 9.1(b) and Lemma 7.3,
```math
\begin{aligned}ℳ_{ℂ1}&=e^{(\delta-1)t}\Bigl[\frac{\tilde m^{BR}(\bar\Phi_1)\tilde m^{BR_\ast}(\bar\Phi_2)}{\kappa_\ast}+O_Q(\varepsilon𝒩)\Bigr]=e^{(\delta-1)t}\Bigl[\frac{m_q^{BR}(\psi_1)m_q^{BR_\ast}(\psi_2)}{|G_q|\kappa_\ast}+O_Q(\varepsilon𝒩)\Bigr]\\&=e^{(\delta-1)t}\Bigl[\frac{m_q^{BR}(\psi_1)\,m_q^{BR_\ast}(\psi_2)}{m_q^{BMS}(\Gamma(q)\backslash G)}+O_Q(\varepsilon𝒩)\Bigr].\end{aligned}\qquad(10.7)
```

### 10.4 Conclusion

Add the three components. By Lemma 9.1(c) $`𝒩\le C_Q|G_q|\|\psi_1\|_{C^1}\|\psi_2\|_{C^1}`$. From (10.2), (10.6), (10.7), for t ≥ t<sub>Q</sub> the left side of (0.1) is at most
```math
C_Q|G_q|\|\psi_1\|_{C^1}\|\psi_2\|_{C^1}\bigl[(1+t)e^{-t}+(1+t)\varepsilon+\varepsilon^{-2}e^{-a_2t}\bigr].
```
Take $`\varepsilon=\varepsilon_Qe^{-a_2t/3}`$. As a<sub>2</sub> ≤ 1, the bracket is $`\le C_Q(1+t)e^{-a_2t/3}\le C_Qe^{-a_2t/4}`$. For 0 ≤ t ≤ t<sub>Q</sub> both terms on the left of (0.1) are $`\le C_Q|G_q|\|\psi_1\|_\infty\|\psi_2\|_\infty`$, because $`m_q(\{\text{preimage of }Q\})=|G_q|\,m(Q)`$ for each of the measures and $`m_q^{BMS}(\Gamma(q)\backslash G)=|G_q|\kappa_\ast`$. So (0.1) holds for all t ≥ 0 with η = a<sub>2</sub>/4, which is admissible. **This proves the Theorem, with C = 3.** $`\blacksquare`$

---

## 11. The requested points, one by one

**Constants.** Each constant depends only on earlier ones in this list. Constants that occur in one proof only (such as c<sub>5</sub>, c<sub>6</sub>, n<sub>3</sub> in Lemma 3.3 or θ<sub>3</sub>, a′, n<sub>0</sub> in Proposition 7.2) are not listed; they are admissible.

| constants | place | depend on |
|---|---|---|
| $`d_0,d_1,R_0,\theta,C_0,C_1,C_2,C_3,C_4,C_A,c_A,H_+,\theta_2,C_5`$ | Sections 2, 3 | Γ (Schottky data, μ) |
| κ<sub>0</sub>(S), q<sub>0</sub>(S) for the finitely many sets $`S_{𝒱_{a,j}}`$ | Lemmas 4.2, 4.4 | Γ, through [BV, Theorem 1] |
| K, η<sub>0</sub>, q<sub>0</sub> | (4.3) | Γ |
| $`E,\epsilon_1,\omega,\epsilon_2,\varsigma_0,N,\varsigma,b_0,\eta_1`$ | Section 6 | Γ |
| E<sub>1</sub>, N<sub>1</sub> | Section 5 | Γ (through b<sub>0</sub>, which is fixed in Section 6 without using Section 5) |
| a<sub>0</sub>, ϱ; a<sub>1</sub>, κ<sub>∗</sub>; a<sub>2</sub>; η = a<sub>2</sub>/4 | Sections 5–8, 10 | Γ |
| t<sub>Q</sub>, c<sub>Q</sub>, C<sub>Q</sub>; ε<sub>Q</sub>; c<sub>Q</sub>′ | Sections 9, 10, 12 | Γ and Q |

Apart from exact identities ($`[\Gamma:\Gamma(q)]=|G_q|`$, $`m_q^{BMS}(\Gamma(q)\backslash G)=|G_q|\kappa_\ast`$, $`m_q(\text{preimage of }Q)=|G_q|\,m(Q)`$, the decomposition (4.1), Lemma 9.1(a),(b), and the unit vector $`|G_q|^{-1/2}1`$ in 10.3) the modulus q enters in two places only: in the condition (q,q<sub>0</sub>) = 1, used in Lemma 4.3 and for π<sub>q</sub>(Γ) = G<sub>q</sub>; and in $`\|\Phi_1\|_{C^1}\|\Phi_2\|_{C^1}\le C_Q|G_q|\|\psi_1\|_{C^1}\|\psi_2\|_{C^1}`$, where |G<sub>q</sub>| ≤ q<sup>3</sup>. All operator bounds are for Hilbert-space valued functions with constants independent of the dimension. No step requires t ≥ C log q.

**Odd functions.** They are the component V<sub>1</sub> of (4.1). On it −e acts by −1, so the sum over Γ = F×{±e} reduces to F at the price of the sign cocycle $`\varepsilon_w(x)=\mathrm{sgn}(c_wx+d_w)`$, and the factor sgn(c<sub>w</sub>) in the Dirichlet series. The transfer operators carry this cocycle (ϑ = 1) from the start. In Section 5 it only changes the phases κ(v), and Lemma 4.3 allows arbitrary phases; in Section 6 it is locally constant and unitary. There is no main term from V<sub>1</sub>, in accordance with $`m_q^{BR}(\psi)=m_q^{BR_\ast}(\psi)=0`$ for odd ψ.

**BMS form and Haar form.** There is no passage from one to the other: Section 9 computes the unfolded integrals for Haar measure itself, and the main term appears directly as a product of a BR and a BR<sub>∗</sub> integral. So no constant has to be controlled in such a passage. The same computation for the BMS measure is in Section 12.

**Frequencies.** The split is at the admissible constant b<sub>0</sub> ≥ 1 instead of 1. For |b| ≤ b<sub>0</sub>, in particular for |b| ≤ 1: Proposition 5.1 for the non-trivial representations (it holds for any fixed b<sub>0</sub>), Proposition 7.2 for the trivial one. For |b| ≥ b<sub>0</sub>: Proposition 6.1 for all representations, the trivial one included. For 1 ≤ |b| ≤ b<sub>0</sub> the first group of statements applies.

**Representation theory of SL<sub>2</sub>(ℤ/qℤ).** For arbitrary q prime to 6 only this is used: the group is perfect, so its non-trivial irreducible representations have dimension ≥ 2 (Lemma 4.1); the regular representation contains every irreducible one, the trivial one once; Schur's lemma. New vectors, the levels q′ | q, the Chinese remainder theorem and lower bounds for dimensions are not needed, because the gap in Lemma 4.3 holds for each non-trivial irreducible representation, whatever its level, and is applied to the operators themselves.

---

## 12. The BMS form (complement; not used above)

**Proposition 12.1.** With the same η, q<sub>0</sub> and under the same assumptions,
```math
\Bigl|\int_{\Gamma(q)\backslash G}\psi_1(ga_t)\psi_2(g)\,dm_q^{BMS}(g)-\frac{m_q^{BMS}(\psi_1)m_q^{BMS}(\psi_2)}{m_q^{BMS}(\Gamma(q)\backslash G)}\Bigr|\le C_Q|G_q|\|\psi_1\|_{C^1}\|\psi_2\|_{C^1}e^{-\eta t}.
```

Here C<sub>Q</sub> can be replaced by a constant that depends only on Γ, as in [OW, Theorem 1.5]: m<sub>q</sub><sup>BMS</sup> is carried by the preimage of the set of all Γg with g<sup>+</sup>, g<sup>−</sup> ∈ Λ, which is compact and a<sub>t</sub>-invariant. So the left side does not change if ψ<sub>1</sub> and ψ<sub>2</sub> are multiplied by a fixed function in C<sub>c</sub><sup>∞</sup>(Γ\\G) that equals 1 on this set, and the C<sup>1</sup> norms grow at most by a constant factor.

*Proof.* Sections 1–8, 9.1, 9.2 and Lemma 9.2 are unchanged (m̃<sup>BMS</sup> replaces dg in (9.3)); in particular F<sub>t</sub>(e) = 0 for t ≥ t<sub>Q</sub>. At fixed x = g<sup>+</sup>, y = g<sup>−</sup> we have $`ds=2\,dc/|c|=2\,dd/|d|`$, so $`d\tilde m^{BMS}=2|x-y|^{-2\delta}d\mu(x)d\mu(y)\frac{dc}{|c|}`$ on G. Let t ≥ t<sub>Q</sub>, w ≠ e, and put ξ = w∞, η = w<sup>−1</sup>∞, $`D=-e^{-t/2}c_w/c`$, k = wga<sub>t</sub>. Use the variable x′ = k<sup>+</sup> = wx ∈ Λ; by (0.4), (2.1) $`d\mu(x)=|c_w|^{-2\delta}|x'-\xi|^{-2\delta}d\mu(x')`$. So
```math
F_t(w)=2|c_w|^{-2\delta}\int_\Lambda\int_\Lambda\int_{ℝ}\frac{\bigl\langle\lambda(w)^{-1}\Phi_1^\sharp(k),\Phi_2^V(g)\bigr\rangle}{|x'-\xi|^{2\delta}|x-y|^{2\delta}}\,\frac{dc}{|c|}\,d\mu(y)\,d\mu(x'),\qquad g=g_{x,\,c,\,1/(c(x-y))}.\qquad(12.1)
```
We compare the integrand with
```math
\chi_\ast(D)\chi_\ast(c)\frac{\bigl\langle\lambda(w)^{-1}\Phi_1^\sharp(k_0),\Phi_2^V(g_0)\bigr\rangle}{|x'-\xi|^{2\delta}|\eta-y|^{2\delta}},\qquad k_0=g^{[\xi,\,1/(D(x'-\xi)),\,D]},\quad g_0=g_{\eta,\,c,\,1/(c(\eta-y))}.\qquad(12.2)
```
Let $`c_Q'=\inf\{|g^+-g^-|:g\in𝒦\}`$, which is positive by (0.2). By (2.1)
```math
|x-\eta|=\frac{|c_w|^{-2}}{|x'-\xi|},\qquad |k^--\xi|=\frac{|c_w|^{-2}}{|y-\eta|},\qquad d(k)=e^{-t/2}c_w(y-\eta)\,d(g)=D\,\frac{y-\eta}{y-x},\quad d(k)-D=D\,\frac{x-\eta}{y-x}.
```

*Where (12.2) is ≠ 0:* |x′−ξ| ≥ c<sub>Q</sub>′, |η−y| ≥ c<sub>Q</sub>′ and $`|c|,|D|\in[c_Q/2,C_Q]`$. So $`C_Q^{-1}\le|c_w|e^{-t/2}\le C_Q`$, and x−η, k<sup>−</sup> − ξ are O<sub>Q</sub>(e<sup>−t</sup>). After increasing t<sub>Q</sub> we get $`|x-y|\ge c_Q'/2`$, $`|x'-k^-|\ge c_Q'/2`$, and $`d(k)-D=O_Q(e^{-t})`$.

*Where the integrand of (12.1) is ≠ 0:* g, k ∈ 𝒦, so |x−y| ≥ c<sub>Q</sub>′, $`|x'-k^-|\ge c_Q'`$, and Lemma 9.2 gives $`|c|,|d(k)|\ge c_Q`$ and $`C_Q^{-1}\le|c_w|e^{-t/2}\le C_Q`$. By (9.6) $`k^--\xi=O_Q(e^{-t})`$; so $`|x'-\xi|\ge c_Q'/2`$ (after increasing t<sub>Q</sub>), hence $`x-\eta=O_Q(e^{-t})`$, $`|\eta-y|\ge c_Q'/2`$ and $`d(k)-D=O_Q(e^{-t})`$, $`|D|\in[c_Q/2,C_Q]`$.

By the last sentence of Lemma 9.2 we may insert $`\chi_\ast(d(k))\chi_\ast(c)`$ into (12.1). In both cases all denominators are bounded below by positive constants that depend only on Γ and Q, and the data of (12.1) and (12.2) differ by O<sub>Q</sub>(e<sup>−t</sup>). So the difference of the two integrands is O<sub>Q</sub>(e<sup>−t</sup> 𝒩) and vanishes unless $`|c|\in[c_Q/2,C_Q]`$ and $`C_Q^{-1}\le|c_w|e^{-t/2}\le C_Q`$. For these w
```math
F_t(w)=2|c_w|^{-2\delta}\Bigl[\int_{ℝ}\bigl\langle\lambda(w)^{-1}P^B(w\infty,-e^{-t/2}c_w/c),R^B(w^{-1}\infty,c)\bigr\rangle\frac{dc}{|c|}+O_Q(e^{-t}𝒩)\Bigr],
```
```math
P^B(\xi,D)=\chi_\ast(D)\int_\Lambda\Phi_1^\sharp\bigl(g^{[\xi,\,1/(D(x'-\xi)),\,D]}\bigr)\frac{d\mu(x')}{|x'-\xi|^{2\delta}},\qquad R^B(\eta,c)=\chi_\ast(c)\int_\Lambda\Phi_2^V\bigl(g_{\eta,\,c,\,1/(c(\eta-y))}\bigr)\frac{d\mu(y)}{|\eta-y|^{2\delta}},
```
and for the other w ≠ e both F<sub>t</sub>(w) and the first term on the right vanish. Here the integrands are read as 0 where the matrices are not defined (x′ = ξ, y = η, D = 0, c = 0). They vanish for |x′−ξ| < c<sub>Q</sub>′ resp. |η−y| < c<sub>Q</sub>′, because then the matrix is not in 𝒦; so $`P^B,R^B\in C_c^1(ℝ^2;V)`$ with the bounds and the parity in (9.5). Form P<sup>B</sup><sub>ε</sub> as in 10.1 and R<sup>B,♯</sup> as in (9.4). With $`A_s(\xi)=\int_0^\infty P^B_\varepsilon(\xi,D)D^{2(s-\delta)-1}dD`$, $`B_s(\eta)=\int_0^\infty R^{B,\sharp}(\eta,c)c^{2(\bar s-\delta)-1}dc`$ the argument of 10.1–10.2 gives
```math
ℐ_V(t)=\frac2{\pi i}\int_{(\delta+a_2)}e^{(s-\delta)t}𝒵(s;A_s,B_s)ds+O_Q\bigl((1+t)(e^{-t}+\varepsilon)𝒩\bigr),
```
because $`\sum|c_w|^{-2\delta}\le C_Q(1+t)`$ over the relevant w. The residue at δ contributes $`4\langle\mu(A_\delta),\mu(B_\delta)\rangle/\kappa_\ast`$, and for V = ℂ1, up to O<sub>Q</sub>(ε𝒩), $`\mu(A_\delta)=\frac12\tilde m^{BMS}(\bar\Phi_1)`$, $`\mu(B_\delta)=\frac12\tilde m^{BMS}(\bar\Phi_2)`$. Conclude as in 10.3, 10.4. □

---

## 13. Relation to the published routes

This section is commentary; nothing in the proof depends on it. Theorem numbers for [MOW] are those of arXiv v3.

* **Oh–Winter** [OW] code the geodesic flow by Markov sections, prove the BMS form for square-free q with the ℓ<sup>2</sup>-flattening lemma (their Lemma 4.7) and new vectors, and deduce the Haar form by an effective version of Roblin's argument. None of these three ingredients is used here.
* **Bourgain–Kontorovich–Magee** [BKM], [MOW, Appendix] treat arbitrary moduli in three steps: the oscillating measure μ on G<sub>q</sub> is dominated by a positive measure ν; long words are cut into blocks of length L with a few free letters each, which are decoupled at the cost of a factor exp(cγ<sup>−L</sup>) per block, and [BV] gives a gap for every block; finally, for words of length ≥ C log q, lower bounds for the dimensions of new representations lead back from ν to μ. I checked the second step because the statement to be proved points to it.
  In arXiv:1507.07993v1 it is asserted that the coefficients of a block are "nearly flat", with ratios $`\beta_j'/\beta_j\le\exp(c\gamma^{-L+1})`$ for different choices of the free letter. This is not correct in general: the Birkhoff sum contains the term at the free letter itself, which changes by O(1) with this letter. So the ratio is bounded but not close to 1, and the next lemma of v1, which loses $`\sqrt{K-1}`$ for a ratio K, gives no gap. The authors have corrected this in the final version [MOW, Appendix, Lemma 40, Theorem 41, Proposition 42]: there the free blocks have two letters, only a bounded ratio is claimed, and the gain comes from one pair of blocks whose quotient moves the given function by a fixed amount. That argument is sound. A reader who wants to adapt the published route should use the final version and not v1.
* **Sarkar** [S, Section 9] argues like the final version (bounded ratio, loss e<sup>Cθ<sup>l</sup></sup> per block, one isolated pair of words), for square-free ideals in SO(n,1). In a remark he notes that for n ≠ 3 a theorem of He and de Saxcé allows one to drop the square-free condition.
* **What is different here** is Lemma 4.3. Passing from ρ to ρ⊗ρ̄ removes the phases, so [BV] gives a gap for the oscillating operators ℒ̂<sub>σ+ib</sub>, |b| ≤ b<sub>0</sub>, directly, one block of two letters at a time and for every irreducible representation separately. The bounded ratio of the coefficients within a block is the constant K of (4.3). There is no domination by a positive measure, no flattening, no dimension bound beyond dim ≥ 2, and no range n ≥ C log q.
* Section 6 is Dolgopyat's method in the vector-valued form that is also used in [OW]; it was rewritten because here the Schottky coding makes the non-integrability explicit in (6.2) and because all representations and the sign cocycle are treated at once.

---

## 14. What this does and does not settle

**Settled** (given the quoted results (Q1)–(Q6)):

1. The theorem as stated, for all q prime to q<sub>0</sub>, square-free or not, with η, q<sub>0</sub> depending only on Γ, C<sub>Q</sub> only on Γ and Q, for all t ≥ 0 and all $`\psi_1,\psi_2\in C_c^1`$, those odd under −e included. The power of q is C = 3; more precisely the factor is $`|G_q|=[\Gamma:\Gamma(q)]`$.
2. The same for the BMS measure (Proposition 12.1).
3. Uniform bounds, in a fixed strip around Re s = δ and for all frequencies, for the transfer operators of Γ twisted by any non-trivial irreducible representation of G<sub>q</sub>, (q,q<sub>0</sub>) = 1, with or without the sign cocycle (Corollary 6.4).

**Not settled:**

1. Moduli that have a common factor with q<sub>0</sub>. Here q<sub>0</sub> contains 6 and the bad moduli of [BV] for finitely many subgroups of Γ; no attempt was made to reduce it, or to treat the powers of the bad primes.
2. Explicit values of η and q<sub>0</sub>: the expansion constants in [BV] are not explicit. Optimality of the exponent 3 or of η is not claimed.
3. Groups Γ with parabolic elements, lattices, and other groups than SL<sub>2</sub>: the coding of Section 1 and the compactness of Λ in ⋃ int I<sub>i</sub> use that Γ is convex cocompact in SL<sub>2</sub>(ℝ) with δ < 1.
4. Resonance-free regions for Γ(q)\\ℍ<sup>2</sup> and counting or sieve applications are not discussed.
5. The proof has been checked by AI agents only, not by a human reader.

---

## 15. Numerical checks (not part of the proof)

Scripts (Python, numpy) are in the folder `checks/`. Example: $`\Gamma=\langle\pm e,\ (2,3;1,2),\ (6,35;1,6)\rangle`$, $`I=[1,3]\cup[5,7]\cup[-3,-1]\cup[-7,-5]`$. Collocation (`ps.py`) gives δ = 0.3206044… and, for μ(Λ) = 1, κ<sub>∗</sub> = 0.836906… The computations are in floating point without error bounds; they test the constants, they prove nothing.

* `count.py`: Section 8 predicts $`\#\{w\in F\setminus e:|c_w|\le T\}\sim\frac{\mu(\Lambda)^2}{\delta\kappa_\ast}T^{2\delta}`$. Quotient count/prediction: 0.985 (T = 10<sup>5</sup>), 1.020 (10<sup>6</sup>), 0.989 (10<sup>7</sup>), 1.0004 (10<sup>8</sup>; 502594 words).
* `mix.py`: direct evaluation of $`e^{(1-\delta)t}\sum_{\gamma\in\Gamma}\int\Phi_1(\gamma ga_t)\Phi_2(g)dg`$ against $`\tilde m^{BR}(\Phi_1)\tilde m^{BR_\ast}(\Phi_2)/\kappa_\ast`$ for explicit functions: quotients 1.042, 0.990, 0.987, 0.996, 0.998, 1.005, 1.006, 0.986 for t = 8, 10, 12, …, 22. This tests all constants of the Haar form, including $`m^{BMS}(\Gamma\backslash G)=\kappa_\ast`$.
* `bms.py`: the BMS form (Proposition 12.1, q = 1), with μ replaced by point masses at the barycentres of the 36 sets Λ<sub>w</sub>, w ∈ 𝒲<sub>3</sub>. Quotient of $`\sum_{\gamma\in\Gamma}\int\Phi_1(\gamma ga_t)\Phi_2(g)d\tilde m^{BMS}`$ and $`\tilde m^{BMS}(\Phi_1)\tilde m^{BMS}(\Phi_2)/\kappa_\ast`$: 1.024, 0.925, 0.959, 0.958, 0.978, 1.011, 0.991, 0.998, 0.998, 1.000 for t = 6, 8, 10, …, 24. With the 108 sets of 𝒲<sub>4</sub> the values for t ≤ 16 are the same to four digits.
* `mixq.py`: as `mix.py`, with the sum over Γ(5) only, i.e. functions on Γ(5)\\G that have both even and odd parts. Quotient to the prediction with the factor $`1/|G_5|=1/120`$, and number of contributing group elements: 0.009 (t = 16, 9 elements), 1.055 (20, 46), 0.588 (24, 117), 1.053 (28, 451), 0.925 (32, 1536), 1.003 (36, 5976). For small t there are too few elements for a test.
* `gap.py`: for all 16 sets 𝒱<sub>a,j</sub> (6 or 7 elements each) and q = 5, 7, 11, 13, 25, the subgroup of G<sub>q</sub> generated by $`\pi_q(S_{𝒱_{a,j}})`$ and, by power iteration, the norm of $`\sum_v\kappa(v)\rho(v)^{-1}`$ on $`\ell^2(G_q)\ominusℂ1`$ (compare Lemma 4.3). Whenever this subgroup is G<sub>q</sub>, the norm is at most 0.94 times |𝒱<sub>a,j</sub>| for κ = 1 and at most 0.83 times |𝒱<sub>a,j</sub>| for three samples of random phases. There are two exceptional cases: for q = 7 and two of the sets the subgroup has order 12 only, although π<sub>7</sub>(Γ) = G<sub>7</sub>. So for Lemma 4.3 the condition on q has to be imposed for each of the sets $`S_{𝒱_{a,j}}`$, as in (4.3); surjectivity of π<sub>q</sub> on Γ alone is not enough.
* `equi.py`: distribution of sgn(c<sub>w</sub>)w mod q over G<sub>q</sub> for |c<sub>w</sub>| ≤ T. The root mean square of the relative deviation from the uniform distribution falls between T = 10<sup>4</sup> and T = 3·10<sup>9</sup> from 0.26 to 0.017 (q = 5), from 1.61 to 0.40 (q = 7), from 1.39 to 0.083 (q = 11), roughly like a power of T.

---

## References

* [OW] H. Oh, D. Winter, *Uniform exponential mixing and resonance free regions for convex cocompact congruence subgroups of SL_2(Z)*, arXiv:1410.4401v3; J. Amer. Math. Soc. 29 (2016), 1069–1115. (Statement and definitions of the measures: Sections 1, 2, 5.)
* [BV] J. Bourgain, P. P. Varjú, *Expansion in SL_d(Z/qZ), q arbitrary*, arXiv:1006.3365v1; Invent. Math. 188 (2012), 151–173. (Theorem 1.)
* [BKM] J. Bourgain, A. Kontorovich, M. Magee, *Thermodynamic expansion to arbitrary moduli*, arXiv:1507.07993v1; superseded by the appendix of [MOW]. (Read for Section 13 only.)
* [MOW] M. Magee, H. Oh, D. Winter, *Uniform congruence counting for Schottky semigroups in SL_2(Z)*, with an appendix by J. Bourgain, A. Kontorovich and M. Magee, arXiv:1601.03705v3; J. reine angew. Math. 753 (2019), 89–135. (Appendix read for Section 13 only.)
* [S] P. Sarkar, *Generalization of Selberg's 3/16 theorem for convex cocompact thin subgroups of SO(n,1)*, arXiv:2006.07787v2; Adv. Math. 409 (2022), 108610. (Section 9 read for Section 13 only.)
* [HLW] S. Hoory, N. Linial, A. Wigderson, *Expander graphs and their applications*, Bull. Amer. Math. Soc. 43 (2006), 439–561. (Theorem 2.4, the discrete Cheeger inequality; quoted as a textbook fact.)
* Textbook facts: Patterson–Sullivan theory for convex cocompact Fuchsian groups; T. Kato, *Perturbation theory for linear operators*, Chapter VII; classification of compact surfaces with boundary; the elementary facts in (Q6).
