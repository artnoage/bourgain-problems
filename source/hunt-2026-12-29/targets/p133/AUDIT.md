*Written by an independent AI agent (Grok Bot using Grok Build) about version 2 of the text in `RESULT.md` of this folder. The published file has an additional heading with the corrections, so line numbers have to be shifted by its length. The programs are in `checks/audit`. No human has checked the proof or this report.*

# Referee report on P133: concentrated mass at blow-up for the L²-critical NLS

30 December 2026.

**Object.** `RESULT.md`, version 2, sha256 `676a0c3d9853909ce20df310e79b96672137eb5640179032a0679523056740c5` (checked). Sections 2, 4, 5, 7, 8 are identical with version 1 (sha256 `7b1061868333922e2ea1f102b7f7c301d7ece95d97e12df9039f406115b1481c`). Line numbers "l." refer to version 2.

**Not audited, as instructed.** Section 6 (Theorem 3), Corollary 4(c), Appendices A and B (Theorem 9, Corollary 10, Theorem 11). A later text that replaces the two appendices was not audited either.

---

## 1. Verdicts

I found no mathematical error and no gap in the audited part.

| Statement | Verdict |
|---|---|
| Theorem 1 (every \(d\ge2\)) | **VALID** |
| Theorem 2 (\(d=2\), every \(m\ge1\)) | **VALID** |
| Corollary 4(a) | **VALID** |
| Corollary 4(b) | **VALID** |
| Corollary 5 | **VALID** (it uses Merle's theorem in the form of his Remark 2; see F7) |
| Proposition 2.1 | **VALID** |
| Proposition 6 | **VALID** |
| Proposition 7 (a conditional statement) | **VALID** |
| Proposition 8 | **VALID** |
| The note as a whole, without Section 6 and the appendices | **VALID WITH MINOR FIXES** |

Lemma 3.1 and Remarks 3.2, 3.3, 4.4, 4.5, 5.9, 5.10 are also correct. The last sentence of Remark 3.3 rests on Appendix A.

The fixes concern credit, wording and one outdated statement about the literature. None of them touches a proof.

---

## 2. Findings

All findings are minor. "Text" is a proposal for the corrected text.

### F1. Summary, last paragraph (l. 17), and Section 11 (l. 710): one overstatement and two credits

*What is wrong.*

1. "New here … is the proof that **these masses** are not integer multiples of \(\|Q\|_2^2\)". "These masses" are the masses of all bound states other than \(Q\). That is not proved, and Section 9, "Not settled", item 7, says so. What is proved: for every \(d\ge2\), the masses \(M(W_m)\) for all \(m\) outside a set of density zero.
2. "That bound states other than \(Q\) give larger concentrated masses is due to Merle (1990)". For *one* point this is older. Merle himself (pp. 224–225) recalls the solutions (2.1) with an arbitrary solution \(R\) of (BS), with \(\|u(t)\|_{L^2(B(0,r))}\to\|u(0)\|_{L^2}\) for every \(r>0\), and calls them "the *only* explicitly known blow-up solutions". [Caz], Remark 6.7.3, which refers to Weinstein, contains Proposition 2.1 for every bound state, with the words "the loss of \(L^2\) norm at blowup is equal to \(\|R\|_{L^2}\) if \(\psi\) is a ground state of (6.6.3), but it is larger if \(\psi\) is an excited state". Merle's own result is the construction with \(k\) points.
3. Approximate values that are visibly not integer multiples were in print before [FG]:
   * [FGW] G. Fibich, N. Gavish, X.-P. Wang, *New singular solutions of the nonlinear Schrödinger equation*, Physica D 211 (2005), 193–220, Section 5.3: \(\|\psi_{ex}^{R^{(1)}}\|_2^2=\|R^{(1)}\|_2^2\cong6.6N_c\), stated there as the mass of the explicit *blow-up solution* built on the first radial excited state.
   * [AMP] A. Alexandrescu, G. D. Montesinos, V. M. Pérez-García, *Stabilization of high-order solutions of the cubic nonlinear Schrödinger equation*, arXiv:nlin/0701009v1 (4 Jan 2007), Phys. Rev. E 75 (2007), 046609, caption of Figure 1: \(N_1\simeq77.17\), \(N_2\simeq195.84\), that is \(6.595\) and \(16.737\) times \(\|Q\|^2\).

*How serious.* Minor (credit, and one sentence that is stronger than the theorem).

*Text for l. 17.* "The one-point solutions (2.1) with an arbitrary bound state are classical ([Mer], pp. 224–225; [Caz], Remark 6.7.3). Merle (1990) constructed solutions with \(k\) such points, and Merle and Raphaël (2005) state explicitly that the masses of all excited states occur as concentrated masses. Approximate values of some of these masses, visibly not integer multiples of \(\|Q\|_2^2\), have been in print since 2005 ([FGW], Section 5.3; [AMP]; [FG], Table I). New here, as far as we could find, is a *proof* that infinitely many of them are not integer multiples of \(\|Q\|_2^2\): for every \(d\ge2\) the masses \(M(W_m)\) for all \(m\) outside a set of density zero."

*Text for l. 710.* Replace "This is due to Merle [Mer]." by "For one blow-up point this is classical ([Mer], pp. 224–225; [Caz], Remark 6.7.3); the construction with \(k\) points is due to Merle [Mer]."

### F2. Summary, first paragraph (l. 7): two caveats belong here

*What is wrong.* Two restrictions are stated only later: the author knows the question only from two later papers (Section 1.2; Section 9, item 10), and nothing is said about generic or stable blow-up (Section 9, item 4).

*How serious.* Minor (presentation). A reader who reads only the Summary takes away "Bourgain's question has the answer no".

*Text (add after the first sentence of the paragraph).* "We take the question as it is quoted by Barbu–Röckner–Zhang and Röckner–Su–Zhang; we have not seen Bourgain's own formulation (Section 1.2). The solutions used are special, explicit ones; nothing is said about generic or stable blow-up."

### F3. Section 8 (l. 619), also l. 661 and l. 690: "the unproved 'Spectral Property'" is out of date

*What is wrong.* There is a computer-assisted proof for \(N=2,3,4\): [FMR] G. Fibich, F. Merle, P. Raphaël, *Proof of a spectral property related to the singularity formation for the L² critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13, Theorem 2. For higher dimensions there is [YRZ] K. Yang, S. Roudenko, Y. Zhao, *Blow-up dynamics and spectral property in the L²-critical nonlinear Schrödinger equation in high dimensions*, arXiv:1712.07647v2 (5 Mar 2019), Nonlinearity 31 (2018), 4354–4392, Theorem 1.1 (numerically assisted; \(5\le d\le10\), and \(d=11,12\) for radial functions). [SZ], which the note cites, mentions [FMR] on p. 6.

Caution: the two papers do not agree for \(N=5,6\). [FMR], Remark 1, says that the property *as stated* is false there. [YRZ] use another boundary condition at infinity, refer to an unpublished erratum to [FMR], and confirm the result for \(d=2,3,4\) (their Appendix D).

*How serious.* Minor. No proof in the note uses the property.

*Text for l. 619.* "([MR], Theorem 2; the 'Spectral Property' used there is proved for \(N=1\); for \(N=2,3,4\) there is a computer-assisted proof [FMR], and for \(5\le N\le10\) a numerically assisted one [YRZ])". In l. 661 write "for \(N\ge2\) this uses the Spectral Property, see Section 8"; in l. 690 add "for \(d=2\) it has a computer-assisted proof [FMR]".

### F4. Section 11 (l. 714): Mizumachi's theorem gives more than the note says

*What is wrong.* "His error bounds imply \(M_m=8\sqrt3\,\pi m+O(1)\), which is not enough for Lemma 3.1." A short additional argument gives \(O(1/m)\). Let \(\varphi\) be the vortex profile and

\[ I(\varphi)=\tfrac12\int\Big(\varphi_r^2+\Big(1+\frac{m^2}{r^2}\Big)\varphi^2\Big)r\,dr-\tfrac14\int\varphi^4r\,dr,\qquad\text{so } M_m=4\pi I(\varphi),\quad I'(\varphi)=0. \]

Let \(T=\chi(r/m)Q_c(r-\bar r)\) with a cut-off \(\chi\) that vanishes for \(r<\frac m2\), and \(w=T-\varphi\). [Miz], Theorem 1, gives \(\|w\|_{H^1}=O(m^{-1/2})\) and \(|\varphi|\le C/m\) for \(r<\frac34m\). Test the equation with \(\varphi\eta^2\), where \(\eta=1\) for \(r<\frac m2\), \(\eta=0\) for \(r>\frac34m\), \(|\eta'|\le C/m\). Since \(\int_{m/2}^{3m/4}\varphi^2r\,dr=O(1/m)\) (there \(T\) is exponentially small), this gives \(\int_{r<m/2}\frac{m^2}{r^2}\varphi^2r\,dr=O(m^{-3})\). As \(I'(\varphi)=0\), Taylor's formula gives \(I(\varphi)=I(T)+O(1/m)=2\sqrt3\,m+O(1/m)\).

*How serious.* Minor (credit).

*Text.* "…his error bounds give \(M_m=8\sqrt3\,\pi m+O(1)\) directly and, because \(M=2\mathcal E\) and \(\mathcal E'(W_m)=0\), even \(M_m=8\sqrt3\,\pi m+O(1/m)\). This would be enough for Lemma 3.1 if \(8\sqrt3\,\pi/\|Q\|^2\) were known to be irrational. In the rational case one needs in addition \(M_m\neq8\sqrt3\,\pi m\) for large \(m\); this is what the strict inequality in Theorem 2, or \(c_2'>0\) in Theorem 1, gives."

### F5. Section 4.2 (l. 154–166) and Section 11 (l. 714): credit for Lemma 4.1 and (4.4)

*What is wrong.* For \(\mu=m^2\), Lemma 4.1 (existence of the minimiser) is Lemma 12 of [FG2] (proof in its Appendix D), and (4.4) (mass equal to twice the minimum, in the normalisation of [FG2]) is Lemma 13 (proof in its Appendix E). They extend Weinstein's argument for \(m=0\). The note cites [FG2] for other statements but not for these.

*How serious.* Minor (credit).

*Text.* "Lemma 4.1 and (4.4) are due to Fibich and Gavish ([FG2], Lemmas 12 and 13), following Weinstein; we give a short proof for all real \(\mu>0\), because we need the dependence on \(\mu\)."

### F6. Section 11 (l. 714): the closest precedent in \(d=3\) is missing

*What is wrong.* [D] T. D'Aprile, *On a class of solutions with non-vanishing angular momentum for nonlinear Schrödinger equations*, Differential Integral Equations 16 (2003), no. 3, 349–384, Theorem 5.1, proves in \(\mathbb R^3\) that solutions \(e^{i\omega\theta/\hbar}v(r,z)\) concentrate on a circle whose radius minimises a reduced function \(r\mapsto r\,E^*(r)\). This is the same mechanism as in Theorem 1. Theorem 1 is not contained in it: she assumes \(2<p<1+\sqrt5\) for the nonlinearity \(|u|^{p-2}u\) (the mass-critical value \(\frac{10}3\) is larger than \(1+\sqrt5\)), and a potential \(V(r,z)\) that is not constant in \(z\).

*How serious.* Minor (credit).

*Text.* "For \(d=3\) and potentials \(V(r,z)\) that are not constant in \(z\), concentration of solutions \(e^{i\omega\theta/\hbar}v(r,z)\) on a circle was proved by D'Aprile [D], Theorem 5.1; her hypotheses exclude the autonomous equation and the mass-critical power."

### F7. Section 7 (l. 601): say why Merle's theorem applies to \(W_m\)

*What is wrong.* Nothing is wrong. But Merle's Theorem and Corollary 3 are stated for *radially symmetric* \(Q_i\), and the functions \(W_m\) are complex-valued and not radial. The note relies on the one-line Remark 2 of [Mer]. I went through his proof with such profiles, and Remark 2 is right:

* Radial symmetry enters only through the exponential decay (his Lemma 3). Every bound state has this decay ([Caz], Theorem 8.1.1).
* The interaction estimate (his Lemma 5) follows for complex numbers from \(|f(a+b)-f(a)-f(b)|\le C(|a|^{4/d}|b|+|b|^{4/d}|a|)\), \(f(z)=|z|^{4/d}z\).
* The uniform bound for \(\int|x|^2|u_\varepsilon(-a)|^2\) (his Lemma 7) needs \(\operatorname{Im}\int\overline{W_i}\,\nabla W_i=0\), which is trivial for real \(Q_i\). It holds for every bound state: test (BS) with \(x_j\overline W\) and take imaginary parts.

There is a harmless slip in [Mer]: the phase \(|x|^2/4t\) in \(Q_T\) must be \(|x-x_i|^2/4t\), otherwise the single terms are not solutions.

*How serious.* Minor (explanation).

*Text.* Add the three points above as a remark after the quotation of Remark 2. One can also refer to R. Côte, S. Le Coz, *High speed excited multi-solitons in nonlinear Schrödinger equations*, arXiv:1007.3034, Theorem 1: multi-solitons built from arbitrary bound states \(\Phi_j\in H^1(\mathbb R^d)\), vortices included.

### F8. Section 8 (l. 643): ambiguous sentence

*What is wrong.* "We do not know whether the masses form a continuum in any dimension." If "the masses" are masses of bound states, this contradicts Propositions 6 and 8 (one value for \(d=1\), countably many for \(d=2\)). Concentrated masses are meant.

*How serious.* Minor (wording).

*Text.* "…and we do not know, in any dimension, whether the set of all concentrated masses is uncountable."

### F9. Proposition 2.1 (l. 91): the hypothesis is automatic, and the regularity should be named

*How serious.* Minor (completeness). For general \(W\in H^1\) the differentiation in the proof needs a word.

*Text.* "By [Caz], Theorem 8.1.1, every bound state is of class \(C^2\) and decays exponentially together with its gradient. So the hypothesis \(|x|W\in L^2\) always holds, and the computation is pointwise."

### F10. Section 3 (l. 118): a number that comes from Section 6

*What is wrong.* The value \(3.7203\ldots\) of \(8\sqrt3\,\pi/\|Q\|^2\) uses the certified value of \(\|Q\|^2\), that is Theorem 3(a). Here this is not said, and the sentence stands inside a computer-free argument. It is only a comment. (Remark 4.4 does say it.)

*How serious.* Minor (wording).

*Text.* "…except for \(d=2\), where it is \(3.7203\ldots\) by Theorem 3(a) (this is not used in the proof)."

### F11. Internal wording

*How serious.* Minor (wording).

* l. 7: delete "**Verdict: PARTIAL-CLAIM.**"
* l. 278: "so the constant proposed in the task is correct" → "so the heuristic constant is correct".
* l. 637: "The next remark shows" → "Proposition 8 shows".

### Optional remarks (no correction needed)

* **O1.** Sections 4.4–4.7 can be replaced by the half-page argument A in Section 5 of this report. It also covers real \(R\) with zeros, and it does not need the monotonicity of \(G\).
* **O2.** In (5.15) the quantity \(e\) can be eliminated: \((2d+5)e=\frac32(d+1)a+\frac12d(d+1)b\) (test the equation with \(x_1^2\,x\cdot\nabla U\)). Then \(\Sigma=\frac{2(d+2)(d+7)a-d(d+4)b}{24(2d+5)}\), and only the Heisenberg inequality is needed. For \(d=2\) this gives the closed form \(c_2'=\frac{4\sqrt3\,\pi(\pi^2-3)}{27}=5.5378\ldots\)
* **O3.** The abstract of [SZ] says that their result "suggests that the \(L^2\) mass that may be concentrated at a point during generic collapse may be unbounded". This fits into Section 9, "Not settled", item 4.
* **O4.** Section 12 (l. 727) gives the direct numerical values \(28.91,\ 179.9,\ 1280.1,\ 10092\) without \(m\) and without an accuracy. Please add both. My own values are in Section 6 of this report; for \(d=4\) they are \(180.00,\ 180.29,\ 180.19\) for \(m=3,6,12\).
* **O5** (Section 6, outside this audit). For \(d=3,4\) the radial bound state with exactly \(k\) zeros is unique up to sign: M. Tang, *Uniqueness of bound states to \(\Delta u-u+|u|^{p-1}u=0\) in \(\mathbb R^n\), \(n\ge3\)*, Invent. Math., published 10 October 2025, Theorem 1. So Theorem 3(c) gives the mass of *the* state with \(k\) zeros.

---

## 3. The points named in the instructions

**(a) Theorem 2.** Every line of Section 4 was re-derived.

* *Compactness.* With \(D+\mu H=N=1\): near \(0\), \(\int_0^\delta f^4r\,dr\le\delta^2/(8\mu)\); near \(\infty\), \(\int_A^\infty f^4r\,dr\le2/A\). On compact sets the functions are equicontinuous. So \(F\) passes to the limit, and the weak limit is a minimiser.
* *Boundary terms in Lemma 4.2.* \(R\) and \(R_s\) are \(O(r^\gamma)\) for every \(\gamma<\sqrt\mu\). The weight \(e^{-2s/3}\) needs \(\gamma>\frac13\), which is possible for \(\mu\ge1\). At infinity the decay is exponential.
* *Key inequality.* The two multiplications give \(P_{4/3}=(2\mu-\frac29)P_{-2/3}\). If \(D\le\mu H\), the two bounds for the variance give \(27\mu-4\le9\mu\), that is \(\mu\le\frac29\). So \(D>\mu H\) for \(\mu\ge1\).
* *Strict monotonicity.* The argument with the minimum point \(\nu\) of \(G\) on \([\mu_1,\mu_2]\) is complete, because \(\Lambda\) is concave and therefore continuous.
* *Lower bound.* (4.7) with its constant, the change of variables (4.8), the partition of unity, the averaging over \(\sigma\), and the choice \(\ell=\epsilon^{-1/4}\) are correct.
* *Upper bound.* \(I(\epsilon)\le2\sqrt3/(1-\epsilon^2/12)\) with \(\epsilon=2/m\) is correct. It needs \(\epsilon<2\sqrt3\), which holds.
* *\(m=1\)* is included everywhere (\(\mu=1\) is allowed in 4.3–4.6, \(\epsilon=2\) in 4.8).

**(b) Lemma 3.1 and Corollary 4.** Correct for every \(q>0\).

* *Rational case:* the classes \(\phi-j\theta+\mathbb Z\) are finitely many, and a positive number in one of them is \(\ge\kappa>0\). So \(J\) is finite.
* *Irrational case:* only \(\varepsilon_j\to0\) is used.
* The numerical value of \(\|Q\|^2\) is not used, and it need not be known whether \(c_d/\|Q\|^2\) is rational.
* \(2m/d\in\mathbb Z\) is equivalent to \(N\mid m\). Finite unions of progressions with different steps are covered.

**(c) Theorem 1.** Every line of Section 5 was re-derived.

* *Uniform Sobolev inequality.* The exponents \(\frac{d-1}d\) and \(\frac3d\), the factor \(X^{1/d}\min(X,X^{-1})^{3/d}\le1\), and the cell \(k=0\) are correct.
* *Which facts about the linearised operator are used?* Only the kernel statement (G2): \(\ker L_\omega=\operatorname{span}\{\partial_jU_\omega\}\) in \(H^1(\mathbb R^{d-1})\). This is Lemma 2.1 of [CGNT], a theorem for all \(n\ge1\) and all energy-subcritical powers. It applies to \(n=d-1\), \(p=1+\frac4d\) for all \(d\ge2\). Nothing about negative eigenvalues is used; the compactness proof of Lemma 5.4 does not need it.
* *Fractional powers (\(d\ge5\), \(p<2\)).* Only the Hölder continuity (5.4) of \(D^2E_m\) with exponent \(\sigma=\min(1,\frac4d)\) is used, and the errors \(O(\varepsilon^{2+\sigma})\) are \(o(\varepsilon^2)\). \(U>0\) is smooth. So this is harmless.
* *Reduction.* \(s'(\tau_m)=\lambda_{\tau_m}(-m\|\zeta\|^2+O(1))\), so \(\lambda_{\tau_m}=0\). The minimum of \(s_0\) at \(\tau=\sqrt2\) is interior and strict.
* *Second order.* \(L\Psi=h\) (Lemma 5.7), (5.13), (5.14), the four integrals of 5.8, (5.15), and \(\Sigma\ge b/12\) are correct. A second derivation gives the same coefficient for all \(d\) (Section 5, B).
* *Positivity.* Correct: \(R^-\) is either \(0\) or bounded below in \(H_m\), and its \(L^{p+1}\) norm tends to \(0\).
* *Schwartz class.* Correct. With \(R=\rho^mv\) the weight in the equation for \(v\) is \(|Y|^{2\kappa}\), \(\kappa=2m/d\), a polynomial; \(v>0\) makes \(v^p\) smooth; Harnack's inequality gives \(|\partial^\alpha v|\le C_\alpha v\).

**(d) Proposition 2.1.** Signs, the relation \(\frac{dp}2=\frac d2+2\), blow-up time, narrow convergence and class of data are correct.

**(e) Corollary 5.** The Theorem (p. 225), Remark 2 (p. 225) and Corollary 3 (p. 227) of [Mer] are quoted correctly. The Theorem is stated for radial \(Q_i\); the application to \(W_m\) is justified by Remark 2, and I checked the proof for complex-valued non-radial profiles (F7). His scaling parameters \(\omega_i\) do not change the masses. The arithmetic part (second differences \(\Delta_m\to0\), not all \(0\); steps smaller than \(\eta\)) is correct.

**(f) Proposition 8.** \(D^2\mathcal E(W_0)=I-K\) with \(K\) compact, the analytic reduction (for \(d=2\) the nonlinearity is a polynomial), the Łojasiewicz inequality in finite dimension, and the covering argument are correct. \(M=2\mathcal E\) for bound states.

---

## 4. Dependence on the parts that were not audited

The proofs of Theorems 1 and 2, Lemma 3.1, Corollary 4(a), (b), Corollary 5 and Propositions 2.1, 6, 7, 8 do not use Theorem 3, Section 6 or the appendices. Only these comments do:

* the number \(3.7203\ldots\) in l. 118 and in Remark 4.4;
* Remark 3.2 (bounds for \(\|Q\|^2\));
* the last sentence of Remark 3.3;
* in Section 9, "Settled": the last sentence of item 1 (Corollary 10), item 2 (Theorem 3), item 4 (Theorem 11).

---

## 5. Second derivations

### A. The lower bound of Theorem 2, without Lemmas 4.2, 4.3 and Sections 4.6, 4.7

**Claim.** \(3F(f)^2<D(f)\,H(f)\,N(f)^2\) for every \(0\ne f\in\mathcal X\).

*Proof.* (1) Put \(t=\frac32r^{2/3}\), \(h(t)=r^{1/3}f(r)\) for \(t>0\), and \(h=0\) for \(t\le0\). Then \(dt=r^{-1/3}dr\), \(h_t=r^{2/3}\big(f'+\frac f{3r}\big)\), and

\[ \int h^4dt=F,\qquad \int h^2dt=K:=\int_0^\infty f^2r^{1/3}dr\le H+N,\qquad \int h_t^2dt=\int_0^\infty\Big(f'+\frac f{3r}\Big)^2r\,dr=D+\tfrac19H, \]

because \(\int_0^\infty ff'dr=0\) by (4.2). Also \(h(0+)=0\), so \(h\in H^1(\mathbb R)\). The sharp Gagliardo–Nirenberg inequality on the line gives \(3F^2<(D+\frac19H)K^3\). It is strict, because extremals have no zeros and \(h\) vanishes on a half-line.

(2) Let \(\mathbb E\) be the expectation for the probability measure \(H^{-1}f^2\frac{dr}r\), \(Y=r^{2/3}\), \(x=D/H\). Then \(K=H\,\mathbb EY^2\) and \(N=H\,\mathbb EY^3\). With \(s=\log r\), \(Y_s=\frac23Y\) (the boundary terms vanish by (4.2)),

\[ \tfrac23H\,\mathbb EY=-2\int ff_s(Y-\mathbb EY)\,ds\le2\,(DH\operatorname{Var}Y)^{1/2}, \]

so \((\mathbb EY)^2\le9x\operatorname{Var}Y\), that is \((\mathbb EY)^2\le\frac{9x}{1+9x}\mathbb EY^2\). Together with \((\mathbb EY^2)^2\le\mathbb EY\,\mathbb EY^3\) this gives \((\mathbb EY^2)^3\le\frac{9x}{1+9x}(\mathbb EY^3)^2\), that is \(K^3\le\frac{9x}{1+9x}HN^2\).

(3) \(3F^2<H\big(x+\frac19\big)\cdot\frac{9x}{1+9x}\,HN^2=xH^2N^2=DHN^2\). ∎

*Consequence.* For all \(\mu>0\): \((D+\mu H)N\ge2\sqrt\mu\,(DH)^{1/2}N>2\sqrt3\sqrt\mu\,F\). Every bound state \(e^{im\theta}R(r)\) with real \(R\) (zeros allowed) satisfies \(D+m^2H=N=\frac12F\), so \(\frac12N>2\sqrt3\,m\) and \(M=2\pi N>8\sqrt3\,\pi m\).

### B. The coefficient \(c_d'\) in Theorem 1

This is a second computation of the coefficient. The control of the errors is the one in Section 5 of the note.

For a bound state \(\int|\nabla W|^2=\frac2{p+1}\int|W|^{p+1}\). So

\[ M(W)=\Big(\frac{p+1}2J(W)\Big)^{d/2},\qquad J(W)=\frac{\int|\nabla W|^2\,\big(\int|W|^2\big)^{2/d}}{\int|W|^{p+1}} . \]

For \(W=e^{im\theta}f\) put \(\rho=\rho_0e^{\varepsilon y}\), \(z=\varepsilon\rho_0\zeta\), \(\varepsilon=1/m\), \(x=(y,\zeta)\in\mathbb R^{d-1}\). Then \(J=(2\pi m)^{2/d}\mathcal J_\varepsilon\) exactly, so

\[ M=2\pi m\Big(\frac{p+1}2\mathcal J_\varepsilon\Big)^{d/2},\qquad\mathcal J_\varepsilon=\frac{A_\varepsilon N_\varepsilon^{2/d}}{F_\varepsilon}, \]
\[ A_\varepsilon=\int\big(f_y^2+f^2+e^{2\varepsilon y}|\nabla_\zeta f|^2\big)dx,\quad N_\varepsilon=\int f^2e^{2\varepsilon y}dx,\quad F_\varepsilon=\int|f|^{p+1}e^{2\varepsilon y}dx . \]

*Order 0.* The critical point for \(\varepsilon=0\) is the ground state \(U=U_3\) with frequency \(3\). With \(B=\int U^2\): \(A_0=dB\), \(F_0=(d+2)B\). This gives \(c_d=2\pi B=2\sqrt2\,\pi\int U_{3/2}^2\), as in the note.

*Order 2.* Put \(f=U+\varepsilon\varphi\), \(\varphi\) odd in \(y\). The coefficient of \(\varepsilon^2\) in \(\log\mathcal J_\varepsilon\) is

\[ \frac2{dB}\Big[\int y^2|\nabla_\zeta U|^2+2\int y^2U^2-\frac d{d+2}\int y^2U^{p+1}\Big]+\frac1{dB}\langle L_3\varphi,\varphi\rangle+\frac4{dB}\int g\varphi,\qquad g=y(U_{yy}-U). \]

It is stationary at \(\varphi=-2\psi\), where \(L_3\psi=g\), \(\psi=\frac y{12}(dU+x\cdot\nabla U)-\frac14y^2U_y\). The last two terms are then \(-\frac4{dB}\int g\psi\). With \(a=\int y^2U^2\) and \(e=\int y^2|\nabla U|^2\):

\[ \int y^2|\nabla_\zeta U|^2=\frac{d-2}{d+1}e,\quad \int y^2U^{p+1}=e-B+3a,\quad \int g\psi=\frac d{12}B-\frac{d+8}{24}a+\Big(\frac{8-d}{8(d+1)}-\frac16\Big)e, \]

and \((2d+5)e=3(d+1)a+\frac12d(d+1)B\). The sum gives, after the scaling from \(U_3\) to \(U_{3/2}\) (which doubles \(a/B\)),

\[ \frac{c_d'}{c_d}=\frac{2(d+2)(d+7)\,\frac ab-d(d+4)}{24(2d+5)},\qquad a=\int x_1^2U_{3/2}^2,\quad b=\int U_{3/2}^2 . \]

This is identical with \(\Sigma/b\) from (5.15) after elimination of \(e\) (O2). With \(a\ge b/2\) it is \(\ge\frac{5d+14}{24(2d+5)}>\frac1{12}\).

---

## 6. Numerical tests (tests, not proof)

Own programs, independent of the author's: sinc collocation and Newton iteration.

* \(d=2\), vortex states: \(M_m/\|Q\|^2=4.1277478,\ 7.6705295,\ 11.3173707,\ 14.9992110,\ 18.6961284,\ 22.4007697\) for \(m=1,\dots,6\), and \(37.2506\) for \(m=10\). The two-sided bound of Theorem 2 holds in all cases. \(m(M_m-8\sqrt3\,\pi m)\) tends to about \(5.538\); the closed form in O2 is \(5.53782\).
* (4.3), Lemma 4.2, the inequality of Lemma 4.3, both variance bounds and the monotonicity of \(G\) hold at all tested values of \(\mu\) between \(0.15\) and \(400\) (the identities to better than \(10^{-11}\)). \(D/(\mu H)=1.406\) at \(\mu=1\). In `sec4_check.py` the Newton iteration does not converge for \(\mu=1,\ 1.5,\ 2\). The values for these \(\mu\), and so the value for \(m=1\) above, come from the continuation in \(\mu\) in `sec4_check2.py`.
* \(c_d=43.531185,\ 228.120988,\ 1425.436,\ 10147.71,\ 80120.55\) and \(c_d'=5.537815,\ 28.90719,\ 180.1372,\ 1279.859,\ 10090.0\) for \(d=2,\dots,6\). (5.15) and the formula in O2 give the same digits; the values agree with Section 12 of the note.
* The exceptional \(m\le100\) of Remark 3.2 are confirmed: \(1,2,4,11,18,43,68,93\).
* The inequality in A was tested on 4000 random functions.
* The reduced equation in \((\rho,|z|)\) was solved directly for \(d=3,4,5\). The solutions are non-negative up to rounding, and \(m(M_m-c_dm)\) approaches \(c_d'\):

| \(d\) | \(m\) | \(m(M_m-c_dm)\) | \(c_d'\) |
|---|---|---|---|
| 3 | 2, 3, 4, 6, 8, 12 | 28.355, 28.788, 28.878, 28.908, 28.911, 28.910 | 28.907 |
| 4 | 3, 6, 12 | 180.004, 180.285, 180.187 | 180.137 |
| 5 | 4, 8 | 1282.73, 1280.98 | 1279.86 |

---

## 7. Literature, credit, overstatement

**Is the negative answer already known?** I found no text which says that excited states answer the question negatively, and no earlier *proof* that the mass of some bound state is not an integer multiple of \(\|Q\|^2\). The numerical fact has been visible in print since 2005 (F1). With F1 and F4–F6 the credit is fair.

**Quotations.** I checked the quotations and attributions in Sections 1.2, 8, 9, 10 and 11 in the sources that I could open, and they are correct: [BRZ] p. 3; [RSZ] pp. 519–520; [CSZ] p. 2; [BW] pp. 198, 201, 209 and the remark on \(d=3\); [MR] preprint p. 7 and Theorem 2; [Ra] pp. 11–12; [Col] p. 5; [FG] Table I; [FG2] Theorem 10, Remark 14, Corollary 16, p. 2710; [Miz] Theorem 1; [PW] Appendix A; [IW]; [CGNT] Section 1, Lemma 2.1, p. 31; [CS] Theorem 1.1; [MPW] Theorem 1.2; [SZ]; [KS]; [MRS]; [RSZ1] Theorem 1.4; [MN]; [MMNR]; [KK]; [MMRS]; [Zh] p. 3; [Caz] Theorems 8.1.1, 8.1.6.

**Is any sentence stronger than what is proved?** One: "these masses" in l. 17 (F1). Section 9 is accurate. In its list "Settled", item 1 (last sentence), item 2 and item 4 rest on parts that I did not audit.

**Is it clear what is not settled?** Yes. The Summary (l. 7), Section 8, Section 9 ("Not settled", items 1, 2, 4, 10) and Section 10.3 say clearly that \(d=1\), the refined question for general data, and the stability part are open. I recommend the two additional caveats in the Summary (F2).

---

## 8. Limits of this audit

* This is an audit by an agent, not external peer review.
* Theorems of other authors are used as stated. I read the statements at the places cited. I went through the proof only for [Mer].
* [Mer] was read as text of the Project Euclid PDF returned by a search tool, [Caz] in the author's version (PDF of 28 Dec 2024), [MR] in the authors' preprint. [FGW], [FMR], [D] and Côte–Le Coz were read as text returned by a search tool.
* Not openly accessible, therefore not seen: Bourgain, GAFA 2000 (only the first pages); P.-L. Lions 1986; Weinstein 1986; Fibich's book; Benci–D'Aprile 2002; Benci–Visciglia 2003; Mizumachi, Differential Integral Equations 2005. An earlier statement in one of these cannot be excluded.
* The unpublished erratum to [FMR] is known to me only from the reference list of [YRZ].

## 9. Files in this folder

`NOTES.md` (working notes); `sec4_check.py`, `sec4_check2.py` (Section 4); `short_ineq.py` (inequality A); `sec5_symb.py` (derivation B, symbolic); `cd_const.py` (\(c_d,c_d'\)); `ring_direct.py` (direct solution for \(d=3,4,5\)); `remark32.py` (Remark 3.2). The printed output of each program is in `out_*.txt`.
