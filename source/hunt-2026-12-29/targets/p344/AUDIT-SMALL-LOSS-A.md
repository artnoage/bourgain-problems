*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-SMALL-LOSS-WHOLE-RANGE.md`. "Part A" is Sections 1 to 6 and 13, "part B" is Sections 7 to 12 and the Appendix, which are audited in `AUDIT-SMALL-LOSS-B.md`. All findings (F1 to F8) are carried out in the published version; the Corollary of F1 with its proof is 13.2a there. sha256 of the original report: 24a1e2db034445d193e0cfe80f0c9c90061820025695226beef2eb13cca83235.*

# Audit A of `NOTE-SMALL-LOSS-WHOLE-RANGE.md`: Sections 1 to 6 and 13

30 December 2026. Object: `NOTE-SMALL-LOSS-WHOLE-RANGE.md` in its first version (sha256 42f4a8df...ceb38). [R] is the companion `NOTE-ALL-DIMENSIONS.md` (sha256 ce8c91a6...). I did not look at other reports.

## 1. Verdict

**Part A as a whole: VALID WITH MINOR FIXES.** I re-derived every statement of Sections 1 to 6 and 13 line by line. I found no gap, no circular choice of constants, and no step that fails. The fixes are one missing standard deduction (F1), one constant (F2), one missing sentence about "\(J\) large" (F3), two inaccurate credits and one missing credit (F4), and cosmetic points (F5 to F8).

Theorem L is proved only together with Sections 7 to 12, the Appendix and [R, Part I, Theorem 1]. I read Sections 7 to 12 only for the way they use part A; this use is correct everywhere (Section 7 below). I noticed no error in their proofs while reading, but this is not an audit of part B. The Appendix (proof of Lemma 8.2) does not use part A; I checked it by hand and found no error, but its verdict also belongs to part B. I did not audit [R].

| Item | Verdict |
|---|---|
| Section 1: statement, (1.1), (H), case \(n=4\), relation to inequality (3) of Bourgain and Demeter | VALID WITH MINOR FIXES (F1) |
| Theorem L | VALID, conditional on part B and on [R, Part I, Theorem 1] |
| Lemma 2.1 | VALID |
| The statements in 2.2 (rescaling), 2.3 (weights) and 2.5 (planks) | VALID |
| 2.4 (the restricted inequality) and Lemma 2.2 | VALID |
| Lemma 2.3 | VALID |
| Proposition 2.4 | VALID |
| 2.8: good exponents, (2.8), equivalence of Theorem L with \(q_*\ge q(n)\) | VALID |
| 3.1 and Lemma 3.1 (a), (b), (c) | VALID |
| 4.1 (exponents, choice of the family, (4.3)) | VALID WITH MINOR FIXES (F2) |
| Lemma 4.1 | VALID |
| Lemma 4.2, (I) and (II) | VALID |
| Lemma 4.3 (a) to (d) | VALID |
| Lemma 4.4 | VALID |
| Proposition 4.5 | VALID WITH MINOR FIXES (F3) |
| Lemma 4.6 | VALID |
| Proposition 5.1 | VALID WITH MINOR FIXES (F2) |
| Lemma 5.2 | VALID |
| 6.1, inequality (6.2) | VALID |
| Proposition 6.1 | VALID |
| Corollary 6.2 (a), (b) | VALID |
| 13.1, inequalities (13.1) | VALID |
| 13.2 | VALID WITH MINOR FIXES (F1, F6) |
| 13.3 | VALID WITH MINOR FIXES (F4) |

## 2. Findings

**F1 (minor). Section 1 and first bullet of 13.2: the step from Theorem L to inequality (3) of Bourgain and Demeter is missing.**
13.2 says that \(\delta^{-\epsilon}\) in the inequality of Bourgain and Demeter can be replaced by \(\exp(C(\log\log\frac1\delta)^C)\). Theorem L is about families of Schwartz functions over disjoint dyadic cubes. Inequality (3) is about one function \(f\), a finitely overlapping cover \(\mathcal P_\delta\), sharp Fourier cut-offs and every \(\delta\). The deduction is standard ([R, Part I, Corollary 2] states it for [R, Part I, Theorem 1]), but the text does not mention it. Moreover \(\log\log\frac1\delta\) makes no sense for \(\delta\) near 1. The claim is true. Corrected text: write \(\log(3+\log\frac1\delta)\) for \(\log\log\frac1\delta\), and add

> **Corollary.** Let \(n\ge4\), \(2\le p<2q(n)\). There is \(C=C(n,p)\) such that for all \(0<\delta\le1\) and all \(f\in L^2(\mathbb R^n)\) whose Fourier transform vanishes outside the union of the regions \(\theta\in\mathcal P_\delta\) of Bourgain and Demeter (the parts \(|\eta-|\xi|^2|\le2\delta\) over the cubes \(C_\theta=c+[-\frac12\delta^{1/2},\frac12\delta^{1/2}]^{n-1}\), \(c\in\frac12\delta^{1/2}\mathbb Z^{n-1}\cap[-\frac12,\frac12]^{n-1}\)),
> \[
> \|f\|_p\le\exp\big(C(\log(3+\log\tfrac1\delta))^C\big)\Big(\sum_{\theta\in\mathcal P_\delta}\|f_\theta\|_p^2\Big)^{1/2}.
> \]
> *Proof.* Let \(s=\frac12\delta^{1/2}\). The faces of the cubes \(C_\theta\) lie on the hyperplanes \(\xi_i\in s\mathbb Z\), so \(C_\theta\) is a union of \(2^{n-1}\) cubes \(\kappa\) of side \(s\) of this grid. For each grid cube \(\kappa\) that lies in some \(C_\theta\) choose one such \(\theta=\theta(\kappa)\), and let \(f_\kappa=1_\kappa(D_x)f\). Then \(f=\sum f_\kappa\). Since \(|\eta-|\xi|^2|\le2\delta\) on the support of \(\hat f\), we have \(f_\theta=1_{C_\theta}(D_x)f\) and \(f_\kappa=1_\kappa(D_x)f_{\theta(\kappa)}\). The operator \(1_\kappa(D_x)\) is a product of \(n-1\) one-dimensional interval multipliers, so \(\|f_\kappa\|_p\le C\|f_{\theta(\kappa)}\|_p\), and each \(\theta\) is used at most \(2^{n-1}\) times. Let \(J\ge0\) with \(2^{-J}\le\delta^{1/2}<2^{1-J}\). Then \(s<2^{-J}\), \(2\delta<8\cdot4^{-J}\), the centres of the \(\kappa\) lie in \((-1,1)^{n-1}\), and a dyadic cube of side \(2^{-J}\) contains at most \(2^{n-1}\) of them. So after a division into \(C(n)\) classes and Galilean transformations (2.2 with \(s=1\)) the \(f_\kappa\) form \(J\)-families with a constant \(A(n)\). They need not be Schwartz functions: apply Theorem L to \(f_\kappa(X)\chi(\epsilon X)\), \(\chi\) a Schwartz function with \(\hat\chi\in C_c^\infty\), \(\chi(0)=1=\|\chi\|_\infty\), and let \(\epsilon\to0\). Finally \(J\le1+\frac12\log_2\frac1\delta\). \(\square\)

The corollary is stated for \(\operatorname{supp}\hat f\subset\bigcup\theta\) because the regions of Bourgain and Demeter do not always cover the whole \(\delta\)-neighbourhood of the paraboloid (for some \(\delta\) a thin strip at the boundary of the cube is missing, and for \(n\ge5\) points near its corners); [R] has the same remark after its Corollary 2.

**F2 (cosmetic). 4.1, used in the proof of Proposition 5.1.** \(\varepsilon_0\) is defined by \(q_--1\ge\frac12(q_*-1)\). The choice of \(\varkappa\) in 5.1 (\(q-1-2q\varkappa\ge2\theta_*=\frac12(q_*-1)\)) needs \(q_--1\ge\frac34(q_*-1)\). The proof of 5.1 says "for small \(\varepsilon\)", but the condition is not in the list of 12.2. Corrected text: in 4.1 replace \(\frac12\) by \(\frac34\). Then \(\varkappa=\frac1{16}(q_*-1)\) works for all \(\varepsilon<\varepsilon_0\).

**F3 (minor). Proposition 4.5 and 12.2, item 9: "\(J\) large".** The proof uses "for large \(J\)" three times: \(C_{\eta,\rho_0}\log(3+J)<(\log(3+J))^{3/2}\), level sets with at most \((\log(3+J))^3\) elements, and \(J\ge C_1\), \((C_1J)^{2N}\le2^{J/4}\) in Lemma 4.2. The proposition only requires \(\varepsilon\le c\rho_0\) and \(C_\sharp\) large, and item 9 only requires (4.3). That is sufficient, but the reason is not given. Corrected text, after (4.3): "Since \(k_0\le dJ\), the second inequality gives \(J\ge C_\sharp/(d\varepsilon^2)\). So all conditions '\(J\) large, depending on \(n,q_*,\eta,\rho_0,R_1\)' hold if \(C_\sharp\) is large." Also the sentence "We first assume that the construction is stopped after at most \((\log(3+J))^{3/2}\) steps" is clearer as: "We carry out at most \(M=\lfloor(\log(3+J))^{3/2}\rfloor\) steps. The count in (4) applies to these steps and shows that there are fewer than \(M\) of them; so the construction ends because there is no jump."

**F4 (minor, should be corrected before publication). 13.3: two credits are inaccurate, one is missing.**
(a) "Refined decoupling, with the square function as a weight as in Proposition 2.4: L. Guth, A. Iosevich, Y. Ou and H. Wang, arXiv:1808.09346." Theorem 4.2 of [arXiv:1808.09346v1](https://arxiv.org/abs/1808.09346v1) has the factor \((M/W)^{\frac12-\frac1p}\), where \(W\) is the number of wave packets and \(M\) bounds the number of them that meet a small cube. The square function does not occur as a weight. A sup-norm version, \(\|f\|_p^p\lesssim_\epsilon R^\epsilon\|(\sum|f_\theta|^2)^{1/2}\|_\infty^{p-2}\|f\|_2^2\), is (11) in Section 2 of Carbery, Li, Pang and Yung, [arXiv:2510.04345v2](https://arxiv.org/abs/2510.04345v2) (13 December 2026), for curves in \(\mathbb R^n\) and \(p=n(n+1)\); they say that as far as they know it has not appeared explicitly before. Corrected text: "Refined decoupling: L. Guth, A. Iosevich, Y. Ou and H. Wang, arXiv:1808.09346v1, Theorem 4.2 (with the number of wave packets in place of the square function). The form with the square function as a weight is [R, Part II, Proposition 3.1]; see the remark at the end of [R, II.3] for its relation to A. Carbery, M. Iliopoulou and H. Wang, and compare (11) in A. Carbery, Z. K. Li, Y. Pang and P.-L. Yung, arXiv:2510.04345v2."
(b) "The idea to use trees of wave packets with constant heights, the masses of slabs, and the almost orthogonality ... is due to Yang". In [arXiv:2612.31158v1](https://arxiv.org/abs/2612.31158v1) there are trees of frequency cells with masses (Definition 5.3, Lemmas 5.7 to 5.10 on the square torus; Lemma 6.15 in general), and an orthogonality in which the mass of a slab is the overlap (Lemmas 6.17, 6.18). There are no trees of wave packets with constant heights. Corrected text: "The masses of slabs along a tree of frequency cells, and the almost orthogonality in the direction transversal to a slab in which the overlap is the mass of the slab, are due to K. Yang (arXiv:2612.31158v1, Section 5.3 and Lemmas 6.15, 6.17, 6.18), who proved an estimate without loss for exponential sums on the square torus for \(2\le p<4\) (Theorem 1.5)."
(c) 6.1 has no reference. The text does not claim that 6.1 is new, but the reader should be told that lower-dimensional decoupling for frequencies in a slab of the width of the caps is known with a loss \(R^\epsilon\). Theorem 1.2(a) of X. Du, Y. Ou, K. Ren and R. Zhang, [arXiv:2309.04501v1](https://arxiv.org/abs/2309.04501v1) (8 September 2023), is refined decoupling for wave packets whose directions lie within \(R^{-1/2}\) of an \(m\)-dimensional subspace, \(2\le p\le\frac{2(m+1)}{m-1}\). For the paraboloid and \(m=n-1\) this is the hypothesis of 6.1, and \(\frac{2(m+1)}{m-1}=p_c(n-1)\). Add to 13.3: "Lower-dimensional (refined) decoupling for frequencies in a slab, with a loss \(R^\epsilon\): X. Du, Y. Ou, K. Ren and R. Zhang, arXiv:2309.04501v1, Theorem 1.2(a)."

**F5 (cosmetic). Header.** [R] is cited under an internal file name, with the hash of an earlier version (27f84cbc...); the companion that comes with this version is `NOTE-ALL-DIMENSIONS.md` (ce8c91a6...). Its Part I normalises the Fourier transform with \(e^{-2\pi ix\cdot z}\), Section 1 here with \(e^{-i(x\cdot\xi+t\eta)}\). The dilation \(f(X)\mapsto f(2\pi X)\) shows that this changes nothing. Half a sentence is enough.

**F6 (cosmetic). 13.2, last bullet.** The list of sources of the loss is incomplete: bounded factors at each level (Lemmas 4.1 and 5.2, Propositions 5.1 and 7.1) multiply to \(C^{\#\mathcal G}\), and \(\#\mathcal G\) is a power of \(\log J\). Add "and the constant factors at each of the \((\log J)^{O(1)}\) levels". The factor \(J^C\) in Proposition 6.1 can be avoided (Section 4.1 below).

**F7 (cosmetic, part B). 10.2: "The planks \(T\in\mathcal T(P)\) are unit cubes now."** In \(P\)-coordinates \(P=[0,1)^d\) has the centre \((\frac12,\dots,\frac12)\), so the planks are sheared unit cubes. They have volume 1 and a diameter \(\le C(n)\), and only this is used.

**F8 (suggestion). Sections 1 and 13.2, \(n\ge7\).** The text says that only a part of the range is covered. It should add that this part is short for large \(n\): (1.1) gives \(q(n)=1+\frac1n+\frac3{n^2}+O(n^{-3})\), while \(\frac{n-1}{n-2}=1+\frac1n+\frac2{n^2}+O(n^{-3})\). So of the interval \([\frac{2(n-1)}{n-2},p_c(n))\), whose length is about \(\frac2n\), the theorem covers 92% for \(n=7\), 80% for \(n=8\), 58% for \(n=10\), 12% for \(n=20\), and asymptotically the fraction \(\frac1n\).

## 3. The check

The letters (a) to (i) here and in Section 8 number groups of questions.

**(a) Section 1.** With F1, Theorem L is inequality (3) of Bourgain and Demeter with another loss. [R, Part I, Theorem 1] is quoted correctly and used with its hypotheses: centres of different cubes of \(\mathcal D_J\) are \(2^{-J}\)-separated, the \(f_\theta\) are Schwartz functions, and the constant depends on \(n,p,L,A_0\) only. It is used in \(\mathbb R^3\) for \(p<4=2q(3)\), and in \(\mathbb R^n\) only to get \(q_*\ge\frac{n-1}{n-2}>1\). (H) has the right exponents: \(\mathbb R^{n-1}\), \(p=2\mathsf q'\), \(\mathsf q'<q(n-1)\). The case \(n=4\) is complete: \(\mathsf q'\in(q_*,2)\) exists since \(q_*<\frac53\), and the limit of \(5\gamma\) in (12.1) is \(2(\frac53-q_*)>0\). For \(n=5,6\) the limit is \(\frac n2(q(n)-q_*)\), for \(n\ge7\) it is \(3(q(n)-q_*)\); (1.1) is exactly the number for which this vanishes.

**(b) Section 2.** Lemma 2.1: the product with \(a_k=ak^{-3/2}\) decays like \(e^{-c|x|^{2/3}}\), faster than every \(e^{-K|x|^{1/2}}\); supports and Poisson summation are right. 2.3(i) to (v) are right (\(R=2A+A^2\) is enough in (ii)). Lemma 2.2: only finitely many pairs \((k,l)\) occur, and the modulation \(e^{-il2^{-2J}t}\) is the same for all \(\theta\). Lemma 2.3: for the near planks the powers of \(2^{-k}\) and \(V\) cancel exactly, each class costs \(CK_q(J)\Lambda_0^q(1+J)\), and there are \(O(1+J)\) classes; the far planks are controlled because \(D_0^{1/2}\ge C_1^{1/2}(1+J)\); the total is a power of \(1+J\); the sum over \(B\) is Minkowski's inequality in \(\ell^q\). Proposition 2.4: the right side of (2.6) is additive in the energies, so the sum over \(\kappa\) is trivial; the weight is almost constant on \(B\) because \(|Z|_\tau\le C2^{-j}|Z|\) and the side of \(B\) is at most \(2^{j+1}\). The recursion \(j\to j-\lceil j/2\rceil\) ends after at most \(1+\log_2j\) steps, and the product of the constants is \(\le\exp(C(\log(3+j))^{A+1})\) if \(q\) is good with the parameter \(A\). 2.8: the good exponents form an interval that contains 1. For \(p<2q(n)\le2q_*\) the exponent \(p/2\) is good, so (1.2) follows for all \(A\) by Lemmas 2.2 and 2.3; the converse holds too. That \(q_*\) is finite is not stated and not needed, because the hypothesis of the contradiction is \(q_*<q(n)\). It is true: one plank through the origin for each \(\theta\) gives \(q_*\le\frac{n+1}{n-1}\).

**(c) Section 3.** \(A_*\) and \(C_0\) depend on \(n\) only. (3.1) maps \(\Theta_{A_*}\) at level \(j'\) to \(\Theta_{a_0}\) at level \(j\le j'-C_0\), and the multiplication by \(\eta_T\) leads back to \(\Theta_{A_*}\); so nothing grows under iteration. In Lemma 3.1(b),(c) the point \(Y_T\) may be far from \(T\); this is compensated by the factor \(e^{4r_T^{1/2}}\) against the overlap \(C2^{in}\).

**(d) Section 4.** *Order:* \(\varepsilon\), then \(A_\varepsilon\), then \(\nu>A_\varepsilon+6\), then \(J\). Because \(q_+\) is not good and every \(K_{q_+}(J)\) is finite, \(\log_2K_{q_+}(J)\ge(\log(3+J))^\nu\) holds for arbitrarily large \(J\), for every \(\nu\); otherwise \(q_+\) would be good. Since \(q_+-1<1\), \(k_0\ge c(\log(3+J))^\nu\), and (4.3) follows. The reduction to \(J\in C_0\mathbb Z\) costs a constant.
*Lemma 4.2:* at most \(N-1\) steps, each with at most \(\frac12(C_1J)^2\) pairs \((\sigma,k)\), so each step costs at most \((C_1J)^{2}\) in height and in measure; the pairs that are left out contribute at most \(2^{-J}\le\frac14\beta_{i-1}\). All sets are measurable. The greedy choice of slabs gives both properties in (T2). In part (II) the old sets of planks are only made smaller (intersection with \(\mathcal T(P)\)), \(m_P\) is not changed, and at the levels \(\ge z\) only \(\mathcal A_z\) shrinks; so (i), (ii) and (T1), (T2) at these levels hold. A cube may lose its parent; the lineage sets take care of this.
*Lemmas 4.3, 4.4:* the constants depend on \(n,q_*\) only, as is necessary for their use in all steps of 4.5.
*Proposition 4.5:* a jump has length \(\ge c\rho_0k_0>C_0\); hence \(z_i\) is not special, and \(z_{i+1}<z_i\). In case (S) the length drops by the factor \(\eta\), so there are at most \(1+\log_{1/\eta}J\) consecutive steps (S). In case (D) the relative height grows by a factor \(\ge\frac53\) once it is \(\ge\frac34\rho_0\), so there are at most \(C_{\rho_0}\) steps (D). So the process stops after at most \(C_{\eta,\rho_0}\log(3+J)\) steps. The total loss is at most \((C_1J)^{2(\log(3+J))^{9/2}}\le2^{\varepsilon k_0}\) by (4.3), with a power of \(\log J\) to spare. A second derivation is in Section 4.2.
*Lemma 4.6:* right, also if \(\operatorname{seq}(p)\) has no point in \((y,y+\frac r2]\).

**(e) Section 5.** Proposition 5.1: \(\mathcal A_z(P)\ne\emptyset\) and \(e_z(P)>0\) by Lemma 4.3(d), so \(\mathfrak B(y)\) is defined and finite. The start at \(s_0=-\log_2C_3\) is what makes the induction work: for \(s=s_0\) all planks are counted. Each cell costs one factor \(C\mathfrak D_{q_-}\), which its own \(L_0\) absorbs, and \(\sum(L_0+\varepsilon h^+)\le\lambda(y,z]\). (5.3) uses the lower bound in the definition of \(\mathcal T^i\) and is claimed only for \(i<I\); for \(i=I\ge s\) the trivial bound is enough. Both sums over \(i\) are bounded, also for \(s_0\le s<0\). Lemma 5.2 is right; the bump \(\zeta\) has frequencies \(\le2^{-b}\), which is all that the orthogonality at the levels up to \(b\) needs, and the factor is \(C^{N+1}\).

**(f) Section 6.** Near a slab \(\{\xi_1\approx s\}\) one has \(\eta'-|\xi''|^2=(\eta-|\xi|^2)+\varrho^2\) with \(\eta'=\eta-2s\varrho-s^2\). For fixed \(z=x_1+2st\) (a measure preserving change of variables) the functions are families for the paraboloid in \(\mathbb R^{n-1}\), \(n-1\ge3\), with a constant \(A(n)\) and with bounded multiplicity of the projected centres. So (6.2) is uniform in the slab. Proposition 6.1: the exponents \(2-\mathsf q'\) and \(1-\mathsf q'\) in (6.4) and the value \(\kappa'=\max(\mathsf q'-1,\frac12)\), also for \(\mathsf q'<\frac32\), are right; Section 4.1 gives a second derivation. Corollary 6.2: the constant in (a) is \(2/\kappa'\le4\); in (b) \(C_s2^{-w^+}+\sqrt d2^{-w}\le C_s2^{-w}\) because \(w^+\ge w+1\). The range is \(q_*<\mathsf q'<q(n-1)\le2\).

**(g) Constants.** The complete list with the order of the choices is in Section 5. There is no circle. (4.1) uses \(C_\sharp\) and \(\mathfrak D'_{\mathsf q'}\) before they are chosen, but it says so, and the order in 12.2 is consistent. Nothing except \(L_0\) and the quantities inside it depends on \(\varepsilon\); nothing else depends on \(J\).

**(h) Section 13.** Both inequalities (13.1) are proved correctly; I also checked them exactly for \(4\le m\le400\). \(q(7)=\frac{119}{90}\), \(q(8)=\frac{1193}{945}\), so \(2q(7)=2.6444...\), \(2q(8)=2.52486...\), \(p_c=2.6666...\), \(2.5714...\) as stated. The remark that \(\kappa'=\mathsf q'-1\) for all \(\mathsf q'\) would give the whole range is right: the limit of \(5\gamma\) is then \(\frac n2(\frac{n+1}{n-1}-q_*)\) for every \(n\). The remarks on what is not proved are right. Corrections: F1, F4, F6.

**(i) Literature.** I found no statement like Theorem L for \(n\ge4\), general functions and \(p\ge\frac{2(n-1)}{n-2}\). Details are in Section 8.

## 4. Second derivations

### 4.1 Proposition 6.1 as a strong type inequality, without level sets and without \(J^C\)

Notation of the proof of Proposition 6.1; \(X:=(2^km)^{\mathsf q'-1}\mathsf E\), and (6.4) reads
\[
A:=\sum_\nu\int|F|^2M_\nu^{2\mathsf q'-2}\le C\mathfrak D'N^{2-\mathsf q'}X,\qquad B:=\sum_\nu\int M_\nu^{2\mathsf q'}\le C\mathfrak D'N^{1-\mathsf q'}X .
\]
(I re-derived (6.4) separately: the exponent of \(N\) in \(A\) is \(\frac{1-(\mathsf q'-1)^2}{\mathsf q'}=2-\mathsf q'\).) Moreover \(|F|\le\sum_\nu M_\nu\).

*If \(\mathsf q'\ge\frac32\):* \(2\mathsf q'-2\ge1\), so \(|F|^{2\mathsf q'-2}\le N^{2\mathsf q'-3}\sum_\nu M_\nu^{2\mathsf q'-2}\), and \(\int|F|^{2\mathsf q'}\le N^{2\mathsf q'-3}A\le C\mathfrak D'N^{\mathsf q'-1}X\).

*If \(1<\mathsf q'<\frac32\):* let \(\vartheta=\mathsf q'-\frac12\in(\frac12,1)\), so \(\vartheta(2\mathsf q'-2)+(1-\vartheta)2\mathsf q'=1\). With \(a=\sum M_\nu^{2\mathsf q'-2}\), \(b=\sum M_\nu^{2\mathsf q'}\) Hölder's inequality for sums gives \(\sum M_\nu\le a^\vartheta b^{1-\vartheta}\). Since \(2\mathsf q'=2\vartheta+1\), \(|F|^{2\mathsf q'}\le(|F|^2a)^\vartheta b^{1-\vartheta}\). Hölder's inequality for integrals gives
\[
\int|F|^{2\mathsf q'}\le A^\vartheta B^{1-\vartheta}\le C\mathfrak D'N^{(2-\mathsf q')\vartheta+(1-\mathsf q')(1-\vartheta)}X=C\mathfrak D'N^{1/2}X .
\]
So \(\int|F_P|^{2\mathsf q'}\le C\mathfrak D'_{\mathsf q'}(j)N^{\kappa'}(2^km)^{\mathsf q'-1}\mathsf E\) in both cases. Chebyshev's inequality is (6.3) without the factor \(J^C\), and Lemma 3.1(c) gives Proposition 6.1. This argument is shorter than the one in the text, and the author may prefer it.

### 4.2 The number of steps in Proposition 4.5, by classes of heights

Carry out at most \(M=\lfloor(\log(3+J))^{3/2}\rfloor\) steps. All trees \(\mathfrak T_i\) are then admissible. Let \(K_i=k_i(z_i)/k_0\), and let \(\varepsilon\) be so small that \(C\varepsilon\le\frac14\rho_0\) for the constants \(C\) below.

(0) Lemma 4.4 holds for every pair \(\mathfrak T_i,\mathfrak T_j\), \(i<j\), with the same constant. Indeed (i), (ii) of Lemma 4.2 are transitive: \(\mathcal A_y\) and \(\mathcal T(Q)\) only shrink from \(\mathfrak T_i\) to \(\mathfrak T_j\), so \(e_j(y)\le2^{k_j(y)-k_i(y)}e_i(y)\), and the proof of Lemma 4.4 uses nothing else.

(1) \(z_1>z_2>\dots\), and the heights at the levels \(\ge z_i\) do not change after step \(i\). So \(k_j(z_i)=K_ik_0\) for \(j\ge i\).

(2) If \(i<j\) and \(z_j\le y_i\), then \(K_j\ge\max(2K_i,\rho_0)-C\varepsilon\). This is Lemma 4.3(b) for \(\mathfrak T_j\), then (0), then the definition of a jump.

(3) Put \(i\) into the class 0 if \(K_i<\frac34\rho_0\), and into the class \(l\ge1\) if \((\frac53)^{l-1}\frac34\rho_0\le K_i<(\frac53)^l\frac34\rho_0\). If \(i<j\) are in the same class, then \(z_j>y_i\). Otherwise (2) gives \(K_j\ge\frac34\rho_0\), so \(K_i\ge\frac34\rho_0\), and then \(K_j\ge2K_i-\frac14\rho_0\ge\frac53K_i\), a contradiction.

(4) So for \(i<j\) in the same class \(y_i<z_j<z_i\). Since \(z_i\in\mathcal S_j\) and \(y_j<z_j<z_i\), \(p^+(y_j)\le z_i\). By (4.7), and because a jump is longer than \(C_0\), \(z_j-y_j\le\eta(p^+(y_j)-z_j)\le\eta(z_i-z_j)<\eta(z_i-y_i)\). The lengths of the jumps of one class lie in \((C_0,J]\) and decrease by the factor \(\eta\) each time. So a class has at most \(1+\log_{1/\eta}J\) members.

(5) \(K_i\le1+C\varepsilon\), so there are at most \(3+\log_{5/3}\frac1{\rho_0}\) classes.

Hence there are at most \((3+\log_{5/3}\frac1{\rho_0})(1+\log_{1/\eta}J)<M\) steps for large \(J\), and the process stops at a tree without jumps. This count does not use the alternation of (S) and (D) and confirms the one in the text.

### 4.3 A consistency test for the exponents

Take one plank through the origin for each \(\theta\), \(m_\theta=2^{-dJ}\). Then \(k(y)=d(J-y)\), \(e(y)=2^{dJ+2y}\), \(\sigma(y^+)=y^+-y\). The relation \(e(y)\approx2^{-(q_*-1)(k(y)-k(z))}e(z)\) holds with equality for \(q_*=\frac{n+1}{n-1}\), and the slab masses are \(2^{-\kappa(k(y)-k(z))}\) with \(\kappa=\frac1{n-1}\). This is exactly the value for which \(q_*-\kappa=\frac n{n-1}\), and for \(\mathsf q'\to\frac n{n-2}\) also the value of \(\frac{\mathsf q'-q_*}{\mathsf q'-1}\). So the exponents of Sections 4 to 6 are consistent with the critical example, and the argument does not claim more than is true. With \(\kappa'=\frac12\) in place of \(\mathsf q'-1\) one gets \(2(\mathsf q'-q_*)=\frac4{(n-1)(n-2)}\) at the same values, and this is \(\ge\frac1{n-1}\) exactly for \(n\le6\), in agreement with (1.1).

## 5. The parameters

Every row uses only the rows above it.

| Parameter | Depends on | Chosen in |
|---|---|---|
| \(b=2\pi\sqrt d\), \(C_d=2+2\sqrt d\), \(a_0=1+\sqrt d\), \(A_*\), \(C_0\), \(C_s=2\sqrt d\), enlarged constants \(A(n),A'(n)\) | \(n\) | 2.3(iv), 2.5, 2.7, 3.1, 4.2, 6.1 |
| \(C_1,C_2\) of Lemma 4.2 | \(n\) | 4.3 |
| \(q_*\) | \(n\) | 2.8 |
| \(\varepsilon_0\), \(\theta_*=\frac14(q_*-1)\), \(\varkappa\), \(C_3\), \(C_{10}=4/\theta_*\) | \(n,q_*\) | 4.1, 5, 10.2 |
| \(\mathsf q',\mathsf a\); then \(\kappa',\kappa,\kappa'',\gamma,\mathfrak D'_{\mathsf q'}\) | \(n,q_*\) | 12.1, 12.2 item 1 |
| \(I\) | \(\kappa'',\gamma\) | item 2 |
| \(\zeta\), \(\delta_5=\frac\zeta{4I}\), \(\delta'=\frac14\delta_52^{-I}\) | \(I,\gamma\) | item 3 |
| \(\eta\) | \(\delta_5,I\) | item 4, (11.1) |
| \(\rho_1=\frac1{100}\), \(\rho_0=2^{-C/\eta}\rho_1\) | \(\eta\) | item 5 |
| \(\varepsilon'\) | \(\gamma,I,\kappa,\delta'\) | item 6 |
| \(R_1\ge R_0(\eta)=4C_0/\eta\) | \(\eta,\delta_5,I\) and the constants of Section 8 | item 7 |
| \(C_\sharp\) | everything above | item 7 |
| \(\varepsilon\); then \(q_\pm\), \(A_\varepsilon\), \(L_0(\cdot)\), \(\nu\) | \(\varepsilon_0,\rho_0,\varepsilon'\); \(C_\sharp\) | item 8, 4.1 |
| \(J\) | everything above | item 9, (4.3) |
| the family, \(\alpha\), \(k_0\); \(\mathcal S\) and the tree; \(y,t\); \(P\); \(t'\) | | 4.1, 4.5, 9.1, 10.1, 11.1 |

Only \(A_\varepsilon,L_0,K_{q_-},\mathfrak D_{q_-},\nu,J\) depend on \(\varepsilon\). The constants in Lemmas 2.2, 2.3, 3.1(c), 4.1, Propositions 2.4, 5.1 and in 7.4 are formed with \(q_-\), which depends on \(\varepsilon\). They are uniform, because \(q_-\) stays in a compact subset of \((1,\frac53)\) that depends on \(q_*\) only.

## 6. Numerical checks (not part of any proof)

The programs are in `checks-small-loss/audit-a`; all assertions hold.

* `n1_exponents.py`: (1.1), (13.1) and the limits in 12.1, exact rational arithmetic, \(4\le n\le400\).
* `n2_prop45.py`, `n2b_adversary.py`, `n2c_adversary.py`: the construction of Proposition 4.5 on artificial height functions that obey Lemmas 4.3 and 4.4. All assertions of 4.5 and 4.6 hold in 6000 random runs. An adversary reaches a number of steps that grows like \(\log J\) (34 steps for \(J=10^{10}\), \(\eta=0.24\), \(\rho_0=0.05\)), always below the bound. This suggests that the order \(\log J\) cannot be improved from these properties of the heights alone.
* `n3_identities.py`: the identities of 2.2, 2.5 and 6.1, the constant in 2.3(iv), the exponents in Proposition 6.1.
* `n4_second_derivations.py`: the class property in 4.2 above (random runs and the adversary; the largest class had 8 members), the pointwise inequality in 4.1 above, (T2) for the greedy slabs in exact arithmetic, the last sum in Proposition 5.1.
* `n5_window.py`: the percentages in F8.

## 7. Use of part A in Sections 7 to 12

I compared every reference with the statement that is proved. All are correct. The ones that need attention:

* 7 (introduction): the monotonicity of \(\mu_b(P)\) follows from the proof of Corollary 6.2(b), not from its statement, as the text says.
* Proposition 7.1, Lemma 7.2: use (4.4), (2.2), Lemma 2.2, \(K_{q_-}\), and slabs of width at most \(C_s2^{-b}\).
* 8.3: Lemma 5.2 is applied to the smooth weights \(\tilde w_Q\) and to balls of radius \(\rho\ge2^{b-y}\); the proof of Lemma 5.2 covers this.
* Proposition 9.1: Lemma 4.3(a),(b),(d), the bound for \(\#\mathcal S\) from 4.5, and (4.3).
* (9.2): Lemma 4.6 with \(r=4t\); needs \(R_1\ge R_0(\eta)\), which is required. (9.3): \(\sum h^-\le\frac12\lambda(y,w]\) by (4.6).
* Lemma 10.1: the second statement of Lemma 4.3(c). 10.2: Proposition 5.1 with \(s=C_{10}\lambda(y,z]\); the exponent \(3-\theta_*C_{10}=-1\) is right.
* Proposition 10.2: (6.5) at the level \(a\). Proposition 10.3: Lemma 3.1(a),(b) with the weight \(\vartheta\), and Lemma 5.2 for \(F_Q\) at the levels \(b<a\), which is the case that Lemma 5.2 allows.
* 11.2: (6.5) at the level \(w\le a\); \((1+\sqrt d)2^{-(w-y)}\le C_s2^{-(w-y)}\).
* 12.1: (13.1) for \(m=n-1\).

## 8. Literature (i)

**No statement like Theorem L was found** for \(n\ge4\), general functions and \(p\ge\frac{2(n-1)}{n-2}\). Unless something else is said I read only the abstract. I searched by topic and did not search for papers that cite the question of Bourgain and Demeter.

* *The question.* Bourgain and Demeter, [arXiv:1403.5335](https://arxiv.org/abs/1403.5335) (TeX source read): after (3), "It is reasonable to hope that in the subcritical regime (3) one may be able to replace \(\delta^{-\epsilon}\) by a constant \(C_{p,n}\) independent of \(\delta\). This is indeed known when \(n=2\) and \(p\le4\)". Stated as open in Bhargava, Chan, Lim and Pang, [arXiv:2402.14756v1](https://arxiv.org/abs/2402.14756v1), Remark 1.2.2 (read), and as Conjecture 1.1 in Oliveira and Ramos, [arXiv:2612.38022v1](https://arxiv.org/abs/2612.38022v1) (22 December 2026; read).
* *\(n=3\), the base dimension of the induction.* Lai and Xu, [arXiv:2612.26385v1](https://arxiv.org/abs/2612.26385v1) (16 December 2026; introduction read), Theorem 1.1: for \(p=4\) and arbitrary functions the best constant is of the order \((1+\log N)^{1/4}\), caps of side \(N^{-1}\). Oliveira and Ramos give another proof of the upper bound. Interpolation with \(p=2\) gives a power of the logarithm for \(2<p<4\). [R] has a constant there. The theorems of both papers on the paraboloid concern \(n=3\) only.
* *\(n=2\).* Guth, Maldague and Wang, [arXiv:2009.07953v1](https://arxiv.org/abs/2009.07953v1) (power of the logarithm at \(p=6\)); Du, [arXiv:2612.14426v1](https://arxiv.org/abs/2612.14426v1) (constant for \(2\le p<6\)) and [arXiv:2612.33886v1](https://arxiv.org/abs/2612.33886v1) (sharp power at \(p=6\)); Li, [arXiv:1711.01202v4](https://arxiv.org/abs/1711.01202v4) (effective constants, \(4<p<6\)).
* *Exponential sums on tori only (one frequency for each cap).* K. Yang, [arXiv:2612.31158v1](https://arxiv.org/abs/2612.31158v1), Theorems 1.5 and 1.7 (read): \(\mathbb T^2\), \(p<4\), and \(\mathbb T^d\), \(p\le2+\frac2d+\varepsilon_d\). Z. Wang, [Hexagon 2612.09439v2](https://hexagonmath.org/abs/2612.09439v2): all flat tori, \(p<2+\frac2d\). L. Wei, [arXiv:2612.43362v1](https://arxiv.org/abs/2612.43362v1) (introduction read): one subcritical estimate without loss implies the endpoint estimate with a power of the logarithm. For \(d=n-1\) one has \(2+\frac2d=\frac{2n}{n-1}<\frac{2(n-1)}{n-2}\).
* *Still with \(\delta^{-\epsilon}\).* Du, Ou, Ren and Zhang, [arXiv:2309.04501v1](https://arxiv.org/abs/2309.04501v1), Theorem 1.2 (read), and Kim, [arXiv:2605.02246v1](https://arxiv.org/abs/2605.02246v1), Theorems 1.7 and 3.1 (read): refined decoupling for frequencies near a lower-dimensional plane. T. Yang, [arXiv:2404.17748v3](https://arxiv.org/abs/2404.17748v3); Guo, Oh, Zhang and Zorin-Kranich, [arXiv:2011.09451v2](https://arxiv.org/abs/2011.09451v2); Guth, Maldague and Oh, [arXiv:2307.06445v2](https://arxiv.org/abs/2307.06445v2).
* *Not comparable.* Cherevan, [arXiv:2510.20834v1](https://arxiv.org/abs/2510.20834v1) (statement read), claims an estimate without \(\epsilon\) at \(p=6\) in \(\mathbb R^{1+3}\) under a hypothesis on the number of caps; this exponent is supercritical. Abstracts only: Kinoshita, Nakamura and Sanwal, [arXiv:2212.01805v2](https://arxiv.org/abs/2212.01805v2) (larger range of \(p\) for frequencies near a sphere in the paraboloid); Glidewell, [arXiv:2610.01567v1](https://arxiv.org/abs/2610.01567v1) (strips in \(\mathbb R^3\)); Cushman, Demeter and Wu, [arXiv:2609.13105v1](https://arxiv.org/abs/2609.13105v1) (arbitrary partitions of the parabola, loss \(N^\epsilon\)); Schippa, [arXiv:2302.10884v3](https://arxiv.org/abs/2302.10884v3) (logarithmic refinement for the cubic moment curve).

Sources of the search: arXiv, zbMATH Open, OpenAlex (it answered part of the queries with HTTP 429), and the titles in the Hexagon listings for September to December 2026. Seven automated requests went to Hexagon's `/search` page before I had read its `robots.txt`, which disallows this page; I stopped at once and used only the listings and abstract pages afterwards.

## 9. What was not done

I did not audit the proofs in Sections 7 to 12, nor [R]. I did not check constants beyond their dependence. The search of the literature cannot exclude a result that is not in these databases or that uses other words.
