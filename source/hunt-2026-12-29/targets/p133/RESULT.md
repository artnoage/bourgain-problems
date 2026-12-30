*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). This is version 2 of the text (sha256 676a0c3d9853909ce20df310e79b96672137eb5640179032a0679523056740c5) with this heading; later on the same day the corrections C40 and C41 (the second half of the question: Sections 0 and 10 and the references) were inserted, and nothing else was changed. An independent AI agent audited Sections 1 to 5, 7 and 8 and the statements about the literature (`AUDIT.md`): every theorem there is correct. The proofs are unrefereed and have not been checked by a human.*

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

**Verdict: PARTIAL-CLAIM.** The first half of the question ("is the concentrated mass of the form \(k\|Q\|_2^2\), \(k\in\mathbb Z_+\)?") is answered in the **negative for every dimension \(d\ge 2\)**, with data in the Schwartz class. Dimension one (for this first half) and the refined question (is every concentrated mass a sum of masses of bound states?) remain open. The second half (stability of the Bourgain–Wang solutions for data in sets of finite codimension) is not treated in this text. Two separate notes prove statements of this kind for \(d=1\) and \(d=2\), the two dimensions of [BW]; for \(d=2\) the proof is computer-assisted at one point. See Section 10.4.

* **Theorem 1** (every \(d\ge2\), no computer). For all large integers \(m\) there are bound states \(W_m=e^{im\theta}R_m\), \(R_m>0\), with \(\|W_m\|_2^2=c_d\,m+c_d'/m+o(1/m)\) and \(c'_d>0\). They are Schwartz functions if \(2m/d\) is an integer.
* **Theorem 2** (\(d=2\), no computer, elementary). For every integer \(m\ge1\) there is a vortex state \(W_m=e^{im\theta}R_m(r)\) with \(8\sqrt3\,\pi m<\|W_m\|_2^2\le 8\sqrt3\,\pi m/(1-\frac1{3m^2})\).
* **Theorem 3** (\(d=2,3,4\), computer-assisted, each part checked by two independent programs). Explicit examples. For \(d=2\): real radial bound states with 1, 2, 3 zeros have masses \(6.5954\ldots\), \(16.7377\ldots\), \(31.3960\ldots\) times \(\|Q\|_2^2\), and vortex states with \(m=1,2,3,4\) have masses \(4.1277\ldots\), \(7.6705\ldots\), \(11.3173\ldots\), \(14.9992\ldots\) times \(\|Q\|_2^2\). For \(d=3\) and \(d=4\): real radial bound states with 1, 2 zeros have masses \(7.4266\ldots\), \(24.0415\ldots\) and \(7.0802\ldots\), \(25.4715\ldots\) times \(\|Q\|_2^2\).
* **Corollary 4** (the answer). A sequence \(Cm+\varepsilon_m\) with \(0<\varepsilon_m\to0\) cannot stay in a lattice. So for every \(d\ge2\) and "almost every" \(m\) the explicit pseudo-conformal solution built on \(W_m\) concentrates at one point a mass that is not an integer multiple of \(\|Q\|_2^2\); no numerical value of \(\|Q\|_2^2\) is needed. The same holds with \(\|Q\|_2^2\) replaced by any other unit \(q>0\), and with finitely many arithmetic progressions instead of one.
* **Theorem 9 and Corollary 10** (\(d\ge4\), no computer, Appendix A). There is a second family, with two angular momenta, whose masses are \(c\,m_1m_2+c'(\frac{m_1}{m_2}+\frac{m_2}{m_1})+o(1)\), \(c'>0\). Hence for \(d\ge4\) the masses that are concentrated at one point by Schwartz data are *dense modulo \(q\)* for every unit \(q>0\).
* **Theorem 11** (\(d=2\), Appendix B; uses a theorem of Lin and Zeng). For *every* bound state \(W\) and an infinite-dimensional set of functions \(z^*\) there are blow-up solutions with \(|u(t)|^2dx\rightharpoonup M(W)\delta_0+|z^*|^2dx\) (analogues of the Bourgain–Wang solutions).
* **Corollary 5** (with Merle's theorem of 1990). The total masses concentrated at finitely many points are asymptotically dense in \([0,\infty)\).

That bound states other than \(Q\) give larger concentrated masses is due to Merle (1990) and is stated explicitly by Merle and Raphaël (2005). New here, as far as we could find, is the proof that these masses are not integer multiples of \(\|Q\|_2^2\).

---

## 1. The question and the results

### 1.1 Notation

\(d\ge1\), \(p=1+\frac4d\),

\[ i\partial_tu+\Delta u+|u|^{p-1}u=0,\qquad x\in\mathbb R^d, \tag{NLS} \]
\[ -\Delta W+W=|W|^{p-1}W,\qquad W\in H^1(\mathbb R^d;\mathbb C),\ W\ne0. \tag{BS} \]

A solution of (BS) is called a *bound state*, \(M(W)=\|W\|_{L^2}^2\) is its *mass*. \(Q\) is the ground state, the unique positive radial solution of (BS). \(\Sigma=\{f\in H^1:|x|f\in L^2\}\); \(\mathcal S\) is the Schwartz space; \(\|\cdot\|\) without index is the \(L^2\) norm. "\(|u(t)|^2dx\rightharpoonup\nu\)" means \(\int\varphi|u(t)|^2dx\to\int\varphi\,d\nu\) for every bounded continuous \(\varphi\).

**Definition.** \(\mathcal M_d\) is the set of all \(M>0\) for which there is a solution \(u\in C([0,1);H^1(\mathbb R^d))\) of (NLS) with \(u(t)\in\mathcal S(\mathbb R^d)\) for all \(t\in[0,1)\), \(\|\nabla u(t)\|\to\infty\) and \(|u(t)|^2dx\rightharpoonup M\delta_0\) as \(t\to1\).

So \(\mathcal M_d\) contains only masses which are concentrated *at one point*, by *Schwartz* data, with *no* residual mass.

### 1.2 The question

Barbu, Röckner and Zhang write ([BRZ], p. 3): "In [10], Bourgain raised an open problem on the quantization property of blow-up solutions, namely, whether the concentration of mass is of the form \(k\|Q\|^2_{L^2}\), \(k\in\mathbb Z_+\)." The same sentence is in [RSZ], pp. 519–520. Reference [10] there is J. Bourgain, *Problems in Hamiltonian PDE's*, GAFA 2000, Special Volume, Part I, 32–56. We had access only to the first two pages of that article, which do not contain the question. So we cannot say whether Bourgain's text has a restriction on \(d\) or on the class of data; we treat the question as quoted. (The reports in the literature are not uniform: Cao, Su and Zhang ([CSZ], p. 2) speak of "The famed mass quantization conjecture, posed by Bourgain [6] and Merle-Raphaël [43]", in which each bubble "concentrates a mass of no less than \(\|Q\|^2_{L^2}\)"; there is no integer in this version, and our examples do not contradict it.) In [BW], p. 198, Bourgain and Wang write (every \(d\)): "one believes that the \(L^2\)-mass going into the blowup is quantized and the blowup solution looks like a superposition of finitely many solutions blowing up at single points", without a formula.

### 1.3 Results

Write \(x=(\rho e^{i\theta},z)\in\mathbb R^2\times\mathbb R^{d-2}\) for \(d\ge2\) (no \(z\) if \(d=2\)).

**Theorem 1.** *Let \(d\ge2\). Let \(U\) be the positive radial solution of \(-\Delta U+\frac32U=U^{p}\), \(p=1+\frac4d\), on \(\mathbb R^{d-1}\), and \(c_d=2\sqrt2\,\pi\int_{\mathbb R^{d-1}}U^2\). There are \(m_d\in\mathbb N\) and a constant \(c_d'\ge c_d/12>0\) such that for every integer \(m\ge m_d\) equation (BS) has a solution*

\[ W_m(x)=e^{im\theta}R_m(\rho,|z|),\qquad R_m \text{ real},\quad R_m>0 \text{ for }\rho>0, \]
\[ M(W_m)=c_d\,m+\frac{c_d'}{m}+o\Big(\frac1m\Big)\qquad(m\to\infty). \]

*If \(2m/d\) is an integer, then \(W_m\in\mathcal S(\mathbb R^d)\).*

(An exact formula for \(c'_d\) is (5.15). For \(d=2\): \(c_2=8\sqrt3\,\pi\).)

**Theorem 2.** *Let \(d=2\). For every integer \(m\ge1\) equation (BS) has a solution \(W_m=e^{im\theta}R_m(r)\in\mathcal S(\mathbb R^2)\) with \(R_m>0\) on \((0,\infty)\) and*

\[ 8\sqrt3\,\pi\,m\;<\;M(W_m)\;\le\;\frac{8\sqrt3\,\pi\,m}{1-\frac1{3m^2}} . \]

**Theorem 3 (computer-assisted).** *(a) Let \(d=2\). There are real radial solutions \(W^{(k)}\in\mathcal S(\mathbb R^2)\) of (BS), \(k=1,2,3\), with exactly \(k\) zeros in \(0<|x|<\infty\), such that*

\[ \begin{aligned} 11.7008965245596538<\ &\|Q\|^2<11.7008965245596540,\\ 6.5954672032902371<\ &M(W^{(1)})/\|Q\|^2<6.5954672032902372,\\ 16.737700226115059<\ &M(W^{(2)})/\|Q\|^2<16.737700226115061,\\ 31.3960625441374<\ &M(W^{(3)})/\|Q\|^2<31.3960625441386. \end{aligned}\]

*(b) Let \(d=2\). For \(m=1,2,3,4\) there is a solution \(W^{[m]}=e^{im\theta}R^{[m]}(r)\in\mathcal S(\mathbb R^2)\) of (BS) with \(R^{[m]}>0\) on \((0,\infty)\) and*

\[ \begin{aligned} 4.1277477973<\ &M(W^{[1]})/\|Q\|^2<4.1277477974,\qquad& 7.6705294781<\ &M(W^{[2]})/\|Q\|^2<7.6705294782,\\ 11.3173706549<\ &M(W^{[3]})/\|Q\|^2<11.3173706550,& 14.9992110005<\ &M(W^{[4]})/\|Q\|^2<14.9992110006. \end{aligned}\]

*(c) Let \(d\in\{3,4\}\). There are real radial solutions \(W_{d,k}\in C^2(\mathbb R^d)\) of (BS), \(k=1,2\), with exactly \(k\) zeros in \(0<|x|<\infty\), which decay exponentially together with their derivatives of order \(\le2\), and*

\[ \begin{aligned} d=3:\quad 7.42667534<\ &M(W_{3,1})/\|Q\|^2<7.42667535,\qquad& 24.0415833<\ &M(W_{3,2})/\|Q\|^2<24.0415834,\\ d=4:\quad 7.08025244<\ &M(W_{4,1})/\|Q\|^2<7.08025245,& 25.4715856<\ &M(W_{4,2})/\|Q\|^2<25.4715857. \end{aligned}\]

*In particular none of these quotients is an integer.*

**Corollary 4 (answer to the question for \(d\ge2\)).** *Let \(d\ge2\), \(N=d/\gcd(d,2)\). Let \(M_m=M(W_m)\) with \(W_m\) from Theorem 1, or from Theorem 2 if \(d=2\).*

*(a) \(M_m\in\mathcal M_d\) for every \(m\in N\mathbb N\) with \(m\ge m_d\) (for every \(m\ge1\) if \(d=2\)).*

*(b) For every \(q>0\) and every finite set \(F\subset\mathbb R\) the set of all \(m\in N\mathbb N\) with \(M_m\in F+q\mathbb Z\) has density zero in \(N\mathbb N\).*

*In particular, for all \(m\in N\mathbb N\) outside a set of density zero, \(M_m\) is a mass concentrated at one point by a solution with Schwartz data, and \(M_m\) is not an integer multiple of \(\|Q\|^2\). The set \(\mathcal M_d\) is not contained in any finite union of arithmetic progressions.*

*(c) (Explicit examples; uses Theorem 3.) The masses of the seven states in Theorem 3(a), (b) belong to \(\mathcal M_2\), and they are not integer multiples of \(\|Q\|^2\). For \(d=3,4\) the masses of the states \(W_{d,1},W_{d,2}\) of Theorem 3(c) are not integer multiples of \(\|Q\|^2\); each of them is concentrated at one point, without residual mass, by a blow-up solution \(u\in C([0,1);\Sigma)\) of the form (2.1).*

**Corollary 5 (total mass; uses a theorem of Merle).** *Let \(d\ge2\) and \(\eta>0\). There is \(X<\infty\) such that every interval of length \(\eta\) contained in \([X,\infty)\) contains the mass \(\|u\|^2\) of a solution \(u\) of (NLS) with \(H^1\) data which blows up in finite time \(T\) and satisfies \(|u(t)|^2dx\rightharpoonup\sum_{i=1}^kM^i\delta_{x_i}\) as \(t\to T\), with finitely many points \(x_i\) and with \(M^i\in\{\|Q\|^2\}\cup\{M_m\}\).*

For \(d\ge4\) there is a stronger statement: \(\mathcal M_d\) is dense modulo every \(q>0\) (Theorem 9 and Corollary 10, Appendix A). For \(d=2\) every mass \(M(W)\) is also concentrated by solutions with a non-trivial residual (Theorem 11, Appendix B). Section 8 contains what we can say about \(d=1\) and about the refined question (Propositions 6, 7, 8).

---

## 2. From bound states to blow-up solutions

This section is well known (Weinstein, Cazenave–Weissler, Merle); we give the computation.

**Proposition 2.1.** *Let \(d\ge1\), let \(W\) be a bound state with \(|x|W\in L^2\). For \(t<0\) put*

\[ u_W(t,x)=|t|^{-d/2}\,W\!\Big(\frac x{|t|}\Big)\exp\Big(-\frac{i|x|^2}{4|t|}+\frac i{|t|}\Big). \tag{2.1}\]

*Then \(u_W\in C((-\infty,0);\Sigma)\) solves (NLS), \(\|u_W(t)\|^2=M(W)\), \(\|\nabla u_W(t)\|\to\infty\) and \(|u_W(t)|^2dx\rightharpoonup M(W)\delta_0\) as \(t\uparrow0\). If \(W\in\mathcal S\), then \(u_W(t)\in\mathcal S\) for all \(t<0\). Hence \(W\in\mathcal S\) implies \(M(W)\in\mathcal M_d\).*

*Proof.* Put \(\lambda=|t|\), so \(\dot\lambda=-1\); \(y=x/\lambda\); \(\Theta=-\frac{|x|^2}{4\lambda}+\frac1\lambda\). Then \(\partial_t\Theta=-\frac{|y|^2}4+\frac1{\lambda^2}\), \(\nabla\Theta=-\frac y2\), \(\Delta\Theta=-\frac d{2\lambda}\), and

\[ i\partial_tu_W=e^{i\Theta}\lambda^{-d/2}\Big[\tfrac{id}{2\lambda}W+\tfrac i\lambda y\cdot\nabla W+\tfrac{|y|^2}4W-\tfrac1{\lambda^2}W\Big](y), \]
\[ \Delta u_W=e^{i\Theta}\lambda^{-d/2}\Big[\tfrac1{\lambda^2}\Delta W-\tfrac i\lambda y\cdot\nabla W-\tfrac{id}{2\lambda}W-\tfrac{|y|^2}4W\Big](y). \]

The sum is \(e^{i\Theta}\lambda^{-d/2-2}(\Delta W-W)(y)=-e^{i\Theta}\lambda^{-dp/2}(|W|^{p-1}W)(y)=-|u_W|^{p-1}u_W\), because \(\frac{dp}2=\frac d2+2\). The mass is clear. \(\nabla u_W=e^{i\Theta}\lambda^{-d/2}(\lambda^{-1}\nabla W-\frac i2yW)(y)\), so \(\|\nabla u_W(t)\|\ge\lambda^{-1}\|\nabla W\|-\frac12\||y|W\|\to\infty\). For bounded continuous \(\varphi\), \(\int\varphi|u_W(t)|^2dx=\int\varphi(\lambda y)|W(y)|^2dy\to\varphi(0)M(W)\) by dominated convergence. The remaining statements are obvious (dilations and multiplication by \(e^{ic|x|^2}\) act continuously on \(\Sigma\) and map \(\mathcal S\) to \(\mathcal S\)). For the last sentence take \(u(t)=u_W(t-1)\), \(0\le t<1\). ∎

Since the Cauchy problem is well posed in \(H^1\) (Ginibre–Velo, Kato), \(u(t)=u_W(t-1)\) is *the* maximal \(H^1\) solution with data \(u_W(-1)\), and its blow-up time is \(1\).

---

## 3. The arithmetic lemma and the proof of Corollary 4

**Lemma 3.1.** *Let \(C\in\mathbb R\) and \(M_j=Cj+\varepsilon_j\) for \(j\ge j_0\), with \(\varepsilon_j>0\) and \(\varepsilon_j\to0\). Let \(q>0\) and let \(F\subset\mathbb R\) be finite. Then the set \(J=\{j\ge j_0:M_j\in F+q\mathbb Z\}\) has density zero, i.e. \(\#(J\cap[1,n])/n\to0\). If \(C/q\) is rational, \(J\) is finite.*

*Proof.* We may assume \(F=\{f\}\). Put \(\theta=C/q\), \(\delta_j=\varepsilon_j/q\), \(\phi=f/q\). Then \(j\in J\) if and only if \(\delta_j\in\phi-j\theta+\mathbb Z\).

*\(\theta\) rational.* The classes \(\phi-j\theta+\mathbb Z\) form a finite set. Each class has a unique representative in \((0,1]\); let \(\kappa>0\) be the smallest of these representatives. A *positive* number in one of these classes is \(\ge\kappa\). So \(j\in J\) implies \(\delta_j\ge\kappa\), which is possible only for finitely many \(j\).

*\(\theta\) irrational.* Let \(0<\eta<\frac12\). For large \(j\) we have \(\delta_j<\eta\), so \(j\in J\) implies that \(j\theta-\phi\) has distance \(<\eta\) from \(\mathbb Z\). By Weyl's theorem the set of these \(j\) has density \(2\eta\). As \(\eta\) is arbitrary, \(J\) has density zero. ∎

The sign condition \(\varepsilon_j>0\) (or only \(\varepsilon_j\neq0\)) is essential: for \(\varepsilon_j=0\) and \(C\in q\mathbb Z\) the conclusion is false. This is why the term \(c_d'/m\) with \(c'_d\ne0\) in Theorem 1 and the strict inequality in Theorem 2 matter: we do not know whether \(c_d/\|Q\|^2\) is an integer, except for \(d=2\), where it is \(3.7203\ldots\)

*Proof of Corollary 4 from Theorems 1, 2, 3.* (a) \(2m/d\in\mathbb Z\) if and only if \(m\in N\mathbb N\). Then \(W_m\in\mathcal S\), and Proposition 2.1 gives \(M_m\in\mathcal M_d\). (b) Apply Lemma 3.1 to \(j\mapsto M_{Nj}=(c_dN)j+\varepsilon_j\). By Theorem 1, \(\varepsilon_j=c_d'/(Nj)+o(1/j)\) is positive for large \(j\) and tends to \(0\). For \(d=2\) one can use Theorem 2 instead: \(0<M_m-8\sqrt3\pi m\le 8\sqrt3\pi\,(3m-\frac1m)^{-1}\). The last two sentences of (b) are the cases \(q=\|Q\|^2\), \(F=\{0\}\), and general \(q,F\) (a finite union of arithmetic progressions with different steps is covered, since a finite union of sets of density zero has density zero). (c) Theorem 3 and Proposition 2.1. ∎

**Remark 3.2.** Theorem 2 and the bounds \(q_-<\|Q\|^2<q_+\) of Theorem 3(a) give \(\frac{8\sqrt3\pi m}{q_+}<\frac{M_m}{\|Q\|^2}<\frac{8\sqrt3\pi m}{(1-1/(3m^2))q_-}\) for the states \(W_m\) of Theorem 2. For \(m=3\) this interval is contained in \((11.16,11.60)\). The program `explicit_m.py` checks with ball arithmetic that it contains no integer for all \(m\le100\) except \(m=1,2,4,11,18,43,68,93\). So for the other \(m\le100\) one needs a computer only for the value of \(\|Q\|^2\).

**Remark 3.3.** If \(c_dN/q\) is irrational, the numbers \(M_{Nj}=c_dNj+o(1)\) are equidistributed modulo \(q\) by Weyl's theorem, so \(\mathcal M_d\) is dense modulo \(q\). This is the case for all \(q>0\) outside a countable set. For \(d\ge4\) Corollary 10 gives density modulo \(q\) for every \(q>0\).

---

## 4. Proof of Theorem 2 (\(d=2\), all \(m\ge1\), no computer)

Here \(p=3\). For \(W=e^{im\theta}R(r)\), \(R\) real, (BS) becomes, with \(\mu=m^2\),

\[ R''+\frac{R'}r-\Big(1+\frac\mu{r^2}\Big)R+R^3=0,\qquad r>0. \tag{4.1}\]

We treat \(\mu>0\) as a real parameter.

### 4.1 The variational problem

Let \(\mathcal X\) be the space of real functions \(f\in H^1_{loc}((0,\infty))\) for which

\[ D(f)=\int_0^\infty f'^2r\,dr,\qquad H(f)=\int_0^\infty f^2\frac{dr}r,\qquad N(f)=\int_0^\infty f^2r\,dr \]

are finite; put \(F(f)=\int_0^\infty f^4r\,dr\) and

\[ \Lambda(\mu)=\inf_{0\ne f\in\mathcal X}\frac{(D(f)+\mu H(f))\,N(f)}{F(f)},\qquad G(\mu)=\frac{\Lambda(\mu)}{\sqrt\mu}. \]

*Pointwise bounds.* Let \(f\in\mathcal X\). Since \(H,N<\infty\), \(f\) tends to \(0\) along a sequence \(r_j\to0\) and along a sequence \(r_j\to\infty\). So \(f(r)^2=2\int_0^rff'=-2\int_r^\infty ff'\), and by Cauchy–Schwarz

\[ \text{(i)}\ f(r)^2\le\int_0^\infty|ff'|dr\le(DH)^{1/2},\qquad \text{(ii)}\ f(r)^2\le\frac2r\int_r^\infty|ff'|\,s\,ds\le\frac2r(DN)^{1/2}. \tag{4.2}\]

By (i), \(F\le(DH)^{1/2}N\), so the quotient is \(\ge(D+\mu H)(DH)^{-1/2}\ge2\sqrt\mu\). Hence \(0<2\sqrt\mu\le\Lambda(\mu)<\infty\).

### 4.2 Minimisers

**Lemma 4.1.** *For every \(\mu>0\) the infimum \(\Lambda(\mu)\) is attained. There is a minimiser \(R\in\mathcal X\cap C^\infty((0,\infty))\), \(R>0\), which solves (4.1) and satisfies*

\[ D(R)+\mu H(R)=N(R)=\tfrac12F(R)=2\Lambda(\mu). \tag{4.3}\]

*Proof.* The quotient does not change if \(f(r)\) is replaced by \(\alpha f(\beta r)\). So there is a minimising sequence with \(D(f_j)+\mu H(f_j)=1=N(f_j)\) and \(F(f_j)\to1/\Lambda(\mu)\). It is bounded in the Hilbert space \(\mathcal X\) (norm\({}^2\) \(D+\mu H+N\)); after passing to a subsequence it converges weakly in \(\mathcal X\) and, because \(|f_j(r)-f_j(s)|\le|\log(r/s)|^{1/2}\), locally uniformly on \((0,\infty)\), to some \(f\). By (4.2)(i) and \(DH\le\frac1{4\mu}\), \(\int_0^\delta f_j^4r\,dr\le\frac{\delta^2}{8\mu}\); by (4.2)(ii), \(\int_A^\infty f_j^4r\,dr\le\frac2AN(f_j)=\frac2A\). So \(F(f)=\lim F(f_j)=1/\Lambda(\mu)>0\), while \(D(f)+\mu H(f)\le1\), \(N(f)\le1\). Hence \(f\) is a minimiser and equality holds in both inequalities. \(|f|\) is also a minimiser; so let \(f\ge0\).

Differentiating the quotient at \(f\) in the direction \(\varphi\in C_c^\infty((0,\infty))\) and using \(D+\mu H=N=1\), \(F=1/\Lambda\), we get \(\int(f'\varphi'r+\mu f\varphi/r+f\varphi r)dr=2\Lambda\int f^3\varphi r\,dr\). So \(f\) is a weak, hence smooth, solution of \(-(rf')'/r+\mu f/r^2+f=2\Lambda f^3\). If \(f(r_0)=0\), then \(f'(r_0)=0\) because \(f\ge0\), so \(f\equiv0\) by uniqueness for the initial value problem; this is impossible. So \(f>0\), and \(R=\sqrt{2\Lambda}f\) has all the properties. ∎

For \(\mu=m^2\) the function \(W=e^{im\theta}R\) satisfies \(M(W)=2\pi N(R)=4\pi\Lambda(m^2)\). So we define \(W_m=e^{im\theta}R_m\) with a minimiser \(R_m\) from Lemma 4.1, and

\[ M(W_m)=4\pi\Lambda(m^2)=4\pi m\,G(m^2). \tag{4.4}\]

### 4.3 Decay and smoothness

Let \(\mu\ge1\), and let \(R\) be as in Lemma 4.1. We use \(s=\log r\); a subscript \(s\) means \(d/ds=r\,d/dr\). Equation (4.1) is

\[ R_{ss}=(\mu+r^2)R-r^2R^3,\qquad r=e^s. \tag{4.5}\]

*As \(r\to0\): \(R=O(r^\gamma)\) and \(R_s=O(r^\gamma)\) for every \(\gamma\in(0,\sqrt\mu)\).* \(R\) is bounded by (4.2)(i), so there is \(s_0\) with \(R_{ss}\ge\gamma^2R\) for \(s\le s_0\). For \(\eta>0\) let \(h=R(s_0)e^{\gamma(s-s_0)}+\eta e^{-\gamma(s-s_0)}\), so \(h_{ss}=\gamma^2h\). \(R-h\) is negative at \(s_0\) and tends to \(-\infty\) as \(s\to-\infty\); at a positive interior maximum we would have \(0\ge(R-h)_{ss}\ge\gamma^2(R-h)>0\). So \(R\le h\), and \(\eta\to0\) gives \(R\le R(s_0)e^{\gamma(s-s_0)}\). On \((-\infty,s_0]\) \(R\) is convex, positive and tends to \(0\) at \(-\infty\), so \(R_s\ge0\) and \(R_s\) is increasing there; hence \(0\le R_s(s)\le R(s+1)-R(s)\le R(s+1)\) for \(s\le s_0-1\).

*As \(r\to\infty\): \(R,R'=O(e^{-r/2})\).* By (4.2)(ii), \(R^2\le C/r\). So \(w=\sqrt rR\) is bounded and \(w''=\big(1+\frac{\mu-1/4}{r^2}-R^2\big)w\ge\frac14w\) for \(r\ge r_0\). The same comparison gives \(w\le w(r_0)e^{-(r-r_0)/2}\); \(w\) is convex, positive and tends to \(0\), so \(w'\le0\) and \(|w'(r)|\le w(r-1)\). By (4.1) and induction all derivatives of \(R\) are \(O(e^{-r/2})\).

*Smoothness at \(0\) for \(\mu=m^2\).* \(W=e^{im\theta}R\) is bounded, \(\int|\nabla W|^2=2\pi(D+m^2H)<\infty\), and \(W\) solves (BS) classically in \(\mathbb R^2\setminus\{0\}\). It is a weak solution in \(\mathbb R^2\): for \(\varphi\in C_c^\infty(\mathbb R^2)\) and cut-offs \(\eta_\delta(x)=\eta(x/\delta)\) which vanish near \(0\) and are \(1\) for \(|x|\ge\delta\) we have \(|\int\varphi\nabla W\cdot\nabla\eta_\delta|\le C\|\nabla W\|_{L^2(|x|\le\delta)}\|\nabla\eta_\delta\|_{L^2}\to0\), since \(\|\nabla\eta_\delta\|_{L^2(\mathbb R^2)}\) does not depend on \(\delta\). As \(|W|^2W=W^2\overline W\) is a polynomial in \(W,\overline W\), elliptic regularity gives \(W\in C^\infty(\mathbb R^2)\). With the decay at infinity \(W\in\mathcal S(\mathbb R^2)\).

### 4.4 Identities

For \(R\) as in 4.3 let \(P_k=\int_{\mathbb R}R^2e^{ks}ds\) and \(T_k=\int_{\mathbb R}R_s^2e^{ks}ds\). By 4.3 (with \(\frac13<\gamma<\sqrt\mu\)) these integrals converge for \(k\ge-\frac23\), and all boundary terms below vanish. We have

\[ P_0=H(R),\quad T_0=D(R),\quad P_2=N(R),\qquad\text{so by (4.3)}\qquad T_0+\mu P_0=P_2. \tag{4.6}\]

**Lemma 4.2.** \(P_{4/3}=(2\mu-\frac29)\,P_{-2/3}\).

*Proof.* Let \(k=-\frac23\), \(A=\int R^4e^{(k+2)s}ds\). Multiply (4.5) by \(R_se^{ks}\) and by \(\frac13Re^{ks}\) and integrate. The first multiplication gives

\[ -\tfrac k2T_k=-\tfrac k2\mu P_k-\tfrac{k+2}2P_{k+2}+\tfrac{k+2}4A,\quad\text{i.e.}\quad \tfrac13T_k=\tfrac\mu3P_k-\tfrac23P_{k+2}+\tfrac13A, \]

and the second one, since \(\int RR_{ss}e^{ks}=-T_k+\frac{k^2}2P_k\),

\[ \tfrac13\big(-T_k+\tfrac29P_k\big)=\tfrac13\big(\mu P_k+P_{k+2}-A\big). \]

Add the two equations: \(\frac2{27}P_k=\frac{2\mu}3P_k-\frac13P_{k+2}\). ∎

### 4.5 The key inequality

**Lemma 4.3.** *Let \(\mu\ge1\) and let \(R\) be as in Lemma 4.1. Then \(D(R)>\mu H(R)\).*

(The radial part of the kinetic energy is larger than the angular part.)

*Proof.* Suppose \(T_0\le\mu P_0\). Then \(P_2\le2\mu P_0\) by (4.6). Let \(\mathbb E\) be the expectation with respect to the probability measure \(P_0^{-1}R^2ds\), and \(Y=e^{2s/3}=r^{2/3}\); \(V=\mathbb E(Y-\mathbb EY)^2\). Then

\[ \mathbb EY^3=\frac{P_2}{P_0}\le2\mu,\qquad \mathbb EY^2=\frac{P_{4/3}}{P_0}=\Big(2\mu-\frac29\Big)\mathbb EY^{-1}\ \text{ by Lemma 4.2}. \]

*Lower bound for \(V\).* Since \(Y_s=\frac23Y\), integration by parts and Cauchy–Schwarz give

\[ \tfrac23P_0\,\mathbb EY=\int R^2Y_s\,ds=-2\int RR_s(Y-\mathbb EY)ds\le2T_0^{1/2}(P_0V)^{1/2}\le2\sqrt\mu\,P_0V^{1/2}, \]

so \(V\ge(\mathbb EY)^2/(9\mu)\).

*Upper bound for \(V\).* Let \(Y'\) be an independent copy of \(Y\). As \(t+1+t^{-1}\ge3\) for \(t>0\),

\[ 3V\le\tfrac12\mathbb E\Big[(Y-Y')^2\Big(\frac Y{Y'}+1+\frac{Y'}Y\Big)\Big]=\tfrac12\mathbb E\Big[\frac{Y^3}{Y'}+\frac{Y'^3}Y-Y^2-Y'^2\Big]=\mathbb EY^3\,\mathbb EY^{-1}-\mathbb EY^2 \]
\[ \le\Big(2\mu-2\mu+\frac29\Big)\mathbb EY^{-1}=\frac{2/9}{2\mu-2/9}\,\mathbb EY^2=\frac{V+(\mathbb EY)^2}{9\mu-1}. \]

So \((27\mu-4)V\le(\mathbb EY)^2\). With the lower bound, \(27\mu-4\le9\mu\), i.e. \(\mu\le\frac29\): a contradiction. ∎

### 4.6 \(G\) is strictly decreasing on \([1,\infty)\)

\(\Lambda\) is an infimum of affine functions of \(\mu\) and finite, so it is concave and continuous on \((0,\infty)\). Let \(\mu\ge1\), and let \(R\) be a minimiser for \(\mu\) as above; write \(D,H,N,F\) for its integrals. For \(\mu'>\mu\)

\[ G(\mu')\le\frac NF\cdot\frac{D+\mu'H}{\sqrt{\mu'}}=:g(\mu'),\qquad g'(\mu')=\frac NF\cdot\frac{\mu'H-D}{2\mu'^{3/2}}<0\ \text{ for }\ \mu'<\frac DH . \]

By Lemma 4.3, \(D/H>\mu\). So \(G(\mu')\le g(\mu')<g(\mu)=G(\mu)\) for \(\mu<\mu'\le D/H\). Now let \(1\le\mu_1<\mu_2\) and let \(\nu\) be a point where the continuous function \(G\) attains its minimum over \([\mu_1,\mu_2]\). By what we have shown \(\nu<\mu_2\) is impossible. So \(\nu=\mu_2\) is the only minimum point and \(G(\mu_2)<G(\mu_1)\).

### 4.7 \(\liminf_{\mu\to\infty}G(\mu)\ge2\sqrt3\)

*The sharp inequality on the line.* For real \(g\in H^1(\mathbb R)\):

\[ \Big(\int(g'^2+g^2)\Big)\int g^2\ \ge\ 2\sqrt3\int g^4. \tag{4.7}\]

Let \(B=\int g^2\), \(\Gamma(y)=\int_{-\infty}^yg^2\), \(c>0\). Then

\[ 0\le\int\big(g'+c(\Gamma-\tfrac B2)g\big)^2=\int g'^2+c\int(\Gamma-\tfrac B2)(g^2)'+c^2\int(\Gamma-\tfrac B2)^2\Gamma'=\int g'^2-c\int g^4+\frac{c^2B^3}{12}. \]

So \(\int g^4\le c^{-1}\int g'^2+cB^3/12\); the best \(c\) gives \(\int g^4\le3^{-1/2}\|g'\|\|g\|^3\), and \(\|g'\|^2+\|g\|^2\ge2\|g'\|\|g\|\) gives (4.7).

*New variables.* Put \(y=\sqrt\mu\log r\), \(\epsilon=2/\sqrt\mu\), so \(r^2=e^{\epsilon y}\). For \(f\in\mathcal X\), as a function of \(y\),

\[ D+\mu H=\sqrt\mu\,A(f),\quad N=\mu^{-1/2}N_\epsilon(f),\quad F=\mu^{-1/2}F_\epsilon(f), \]
\[ A(f)=\int_{\mathbb R}(f_y^2+f^2)dy,\quad N_\epsilon(f)=\int_{\mathbb R}f^2e^{\epsilon y}dy,\quad F_\epsilon(f)=\int_{\mathbb R}f^4e^{\epsilon y}dy. \]

Hence

\[ G(\mu)=I(\epsilon):=\inf_{0\ne f\in\mathcal X}\frac{A(f)N_\epsilon(f)}{F_\epsilon(f)},\qquad\epsilon=\frac2{\sqrt\mu}. \tag{4.8}\]

*Localisation.* Let \(f\in\mathcal X\) and \(\ell>1\). For \(\sigma\in[0,\ell^2)\) let \(z_j=\sigma+j\ell^2\), \(j\in\mathbb Z\), let \(\psi(t)=\frac\pi2(t+\frac12)\) for \(|t|\le\frac12\), \(\psi=0\) for \(t<-\frac12\), \(\psi=\frac\pi2\) for \(t>\frac12\), and

\[ \chi_j(y)=\sin\psi\Big(\frac{y-z_j}\ell\Big)\cos\psi\Big(\frac{y-z_{j+1}}\ell\Big). \]

Then \(\sum_j\chi_j^2=1\), \(\sum_j\chi_j'^2\le\frac{\pi^2}{4\ell^2}\le\frac3{\ell^2}\), \(\chi_j\) is supported in an interval \(J_j\) of length \(\ell^2+\ell\le2\ell^2\), and \(\sum_j\chi_j^4=1\) outside \(\mathcal T_\sigma=\bigcup_j[z_j-\frac\ell2,z_j+\frac\ell2]\). Put \(f_j=\chi_jf\). Since \(\sum\chi_j\chi_j'=0\),

\[ \sum_jA(f_j)=A(f)+\int\sum_j\chi_j'^2f^2\le\Big(1+\frac3{\ell^2}\Big)A(f),\qquad\sum_jN_\epsilon(f_j)=N_\epsilon(f). \]

Every \(y\) belongs to \(\mathcal T_\sigma\) for a fraction \(1/\ell\) of all \(\sigma\in[0,\ell^2)\). So we can choose \(\sigma\) with \(\int_{\mathcal T_\sigma}f^4e^{\epsilon y}dy\le\ell^{-1}F_\epsilon(f)\), and then \(\sum_jF_\epsilon(f_j)\ge(1-\frac1\ell)F_\epsilon(f)\). On \(J_j\) the weight \(e^{\epsilon y}\) lies between \(e_j:=\min_{J_j}e^{\epsilon y}\) and \(e^{2\epsilon\ell^2}e_j\). By (4.7)

\[ F_\epsilon(f_j)\le e^{2\epsilon\ell^2}e_j\int f_j^4\le\frac{e^{2\epsilon\ell^2}}{2\sqrt3}A(f_j)\,e_j\!\int f_j^2\le\frac{e^{2\epsilon\ell^2}}{2\sqrt3}A(f_j)N_\epsilon(f_j). \]

Sum over \(j\) and use \(\sum_jA(f_j)N_\epsilon(f_j)\le\sum_jA(f_j)\sum_jN_\epsilon(f_j)\):

\[ I(\epsilon)\ \ge\ 2\sqrt3\,\Big(1-\frac1\ell\Big)\Big(1+\frac3{\ell^2}\Big)^{-1}e^{-2\epsilon\ell^2}\qquad\text{for all }\ell>1. \]

With \(\ell=\epsilon^{-1/4}\) and \(\epsilon\to0\) we get \(\liminf_{\epsilon\to0}I(\epsilon)\ge2\sqrt3\).

### 4.8 Upper bound

Take \(f(y)=\operatorname{sech}(\sqrt3\,y)\) in (4.8), \(0<\epsilon\le2\). \(f\in\mathcal X\), because \(\epsilon<2\sqrt3\). \(\int f^2dy=\int f_y^2dy=\frac2{\sqrt3}\), so \(A(f)=\frac4{\sqrt3}\). Integrating \((\operatorname{sech}^2x)''=4\operatorname{sech}^2x-6\operatorname{sech}^4x\) against \(e^{\alpha x}\), \(|\alpha|<2\), gives \(\int\operatorname{sech}^4x\,e^{\alpha x}dx=\frac{4-\alpha^2}6\int\operatorname{sech}^2x\,e^{\alpha x}dx\). With \(\alpha=\epsilon/\sqrt3\),

\[ I(\epsilon)\le\frac4{\sqrt3}\cdot\frac6{4-\epsilon^2/3}=\frac{2\sqrt3}{1-\epsilon^2/12}. \]

For \(\mu=m^2\): \(\epsilon^2/12=\frac1{3m^2}\).

### 4.9 End of the proof

By 4.6 and 4.7, \(G(\mu)>G(\mu+1)\ge\lim_{\mu'\to\infty}G(\mu')\ge2\sqrt3\) for all \(\mu\ge1\). By 4.8, \(G(m^2)\le2\sqrt3\,(1-\frac1{3m^2})^{-1}\). Insert both in (4.4). ∎

**Remark 4.4.** The leading term is the picture described in the literature (Fibich–Gavish [FG], formally): the vortex is a thin ring of radius \(\approx\sqrt2\,m\) which carries the one-dimensional soliton with frequency \(1+\frac{m^2}{2m^2}=\frac32\). \(M_{m+1}-M_m\to8\sqrt3\,\pi=43.5311\ldots\); so the constant proposed in the task is correct, and \(8\sqrt3\,\pi/\|Q\|^2=3.72032\ldots\) by Theorem 3.

**Remark 4.5.** \(M_m\) is the smallest mass of all bound states \(e^{im\theta}R(r)\) with real \(R\): for such \(R\) the identities \(D+m^2H=N=\frac12F\) hold (test (BS) with \(\overline W\) and use the Pohozaev identity), so \(\Lambda(m^2)\le(D+m^2H)N/F=\frac12N\). We do not use this.

---

## 5. Proof of Theorem 1 (every \(d\ge2\))

Throughout \(d\ge2\), \(p=1+\frac4d\), \(n=d-1\), \(m\in\mathbb N\), \(\varepsilon=1/m\). Points of \(\mathbb R^n\) are \(x=(x_1,z)\), \(x_1\in\mathbb R\), \(z\in\mathbb R^{d-2}\) (no \(z\) if \(d=2\)). A function is called *symmetric* if it is real and depends on \(z\) only through \(|z|\) (no condition on \(z\) if \(d=2\)). \(C,c>0\) are constants which depend only on \(d\) and may change from line to line; all \(O(\cdot)\) are uniform in \(\tau\in[1,2]\) and in \(m\ge m_1\), where \(m_1\) depends only on \(d\) and may be increased.

The idea: \(W_m\) is concentrated near the circle \(\rho=\tau m\), \(z=0\), where it looks like a ground state in the \(d-1\) variables \((\rho-\tau m,z)\) with frequency \(1+\tau^{-2}\). The reduced energy \(\tau(1+\tau^{-2})^{3/2}\) has its minimum at \(\tau=\sqrt2\).

### 5.1 Ground states on \(\mathbb R^n\)

We use the following known facts. Note \(1<p<1+\frac4{n-2}\) (\(p<\infty\) if \(n\le2\)).

(G1) \(-\Delta U+U=U^p\) has a unique positive radial solution \(U_1\in H^1(\mathbb R^n)\); it is smooth, and it decays exponentially together with its derivatives up to order three. ([CGNT], Section 1, for existence, uniqueness, smoothness, monotonicity and exponential decay; the decay of the derivatives follows from elliptic estimates.) For \(\omega>0\), \(U_\omega(x)=\omega^{d/4}U_1(\sqrt\omega x)\) solves \(-\Delta U+\omega U=U^p\).

(G2) (nondegeneracy) The kernel of \(L_\omega=-\Delta+\omega-pU_\omega^{p-1}\) in \(H^1(\mathbb R^n)\) is spanned by \(\partial_1U_\omega,\dots,\partial_nU_\omega\) ([CGNT], Lemma 2.1, for all \(n\ge1\) and all \(p\in(1,1+\frac4{n-2})\); the general case goes back to Kwong and Weinstein, see there). So a *symmetric* \(v\in H^1(\mathbb R^n)\) with \(L_\omega v=0\) is a multiple of \(\partial_1U_\omega\).

(G3) Let \(A=\int|\nabla U_\omega|^2\), \(B=\int U_\omega^2\), \(P=\int U_\omega^{p+1}\). From \(A+\omega B=P\) and the Pohozaev identity \(\frac{n-2}2A+\frac n2\omega B=\frac n{p+1}P\), with \(p+1=\frac{2(d+2)}d\), we get \(A=\frac n3\omega B\), \(P=\frac{d+2}3\omega B\). Hence

\[ \int(\partial_1U_\omega)^2=\frac\omega3\int U_\omega^2,\qquad S(\omega):=\int\Big[\tfrac12|\nabla U_\omega|^2+\tfrac\omega2U_\omega^2-\tfrac{U_\omega^{p+1}}{p+1}\Big]=\frac\omega3\int U_\omega^2=\frac{b_1}3\,\omega^{3/2}, \tag{5.1}\]

where \(b_1=\int U_1^2\) and \(\int U_\omega^2=\omega^{1/2}b_1\).

### 5.2 The functional

Let \(\mathbb H=(0,\infty)\times\mathbb R^{d-2}\ni(\rho,z)\), and let \(H_m\) be the Hilbert space of all symmetric \(f\in H^1_{loc}(\mathbb H)\) with

\[ \|f\|_m^2=\frac1m\int_{\mathbb H}\Big(|\nabla f|^2+\Big(1+\frac{m^2}{\rho^2}\Big)f^2\Big)\rho\,d\rho dz<\infty . \]

Its scalar product is \(\langle\cdot,\cdot\rangle_m\). On \(H_m\) let

\[ E_m(f)=\tfrac12\|f\|_m^2-\frac1{(p+1)m}\int_{\mathbb H}|f|^{p+1}\rho\,d\rho dz . \]

**Lemma 5.1.** *(a) For symmetric \(f\): \(f\in H_m\) if and only if \(e^{im\theta}f(\rho,z)\in H^1(\mathbb R^d;\mathbb C)\), and \(\|e^{im\theta}f\|_{H^1}^2=2\pi m\|f\|_m^2\). (b) If \(0\neq f\in H_m\) and \(DE_m(f)=0\), then \(W=e^{im\theta}f\) is a bound state and*

\[ M(W)=4\pi m\,E_m(f). \tag{5.2}\]

*Proof.* (a) For \(\rho>0\), \(|\nabla(e^{im\theta}f)|^2=|\nabla f|^2+m^2f^2/\rho^2\). This gives the formula for the norms on \(\mathbb R^d\setminus\{\rho=0\}\). If \(f\in H_m\), then \(W=e^{im\theta}f\) has weak derivatives in \(L^2\) on the whole of \(\mathbb R^d\): take cut-offs \(\eta_\delta=\eta(\rho/\delta)\) vanishing near \(\rho=0\) with \(\eta_\delta=1\) for \(\rho\ge\delta\); for \(\varphi\in C_c^\infty(\mathbb R^d)\), \(\int|W\varphi\nabla\eta_\delta|\le C\int_{\rho<\delta}\frac{|W|}\rho|\varphi|\to0\), because \(W/\rho\in L^2\).

(b) Let \(\mathcal E(W)=\int\frac12|\nabla W|^2+\frac12|W|^2-\frac1{p+1}|W|^{p+1}\) on the real Hilbert space \(H^1(\mathbb R^d;\mathbb C)\); \(\mathcal E(e^{im\theta}f)=2\pi mE_m(f)\). Consider the maps \(\Phi\mapsto e^{-im\alpha}\Phi(\rho e^{i(\theta+\alpha)},z)\), \(\Phi\mapsto\Phi(\rho e^{i\theta},Oz)\) with \(O\in O(d-2)\), and \(\Phi\mapsto\overline{\Phi(\rho e^{-i\theta},z)}\). They generate a compact group \(\mathcal G\) of real-linear isometries which leave \(\mathcal E\) invariant, and the space of fixed points of \(\mathcal G\) is \(\{e^{im\theta}g:g\in H_m\}\). \(W\) is a fixed point. So for every \(\Phi\in H^1(\mathbb R^d;\mathbb C)\) and every \(g\in\mathcal G\), \(D\mathcal E(W)\Phi=D\mathcal E(W)g\Phi\). Averaging over \(\mathcal G\) gives \(D\mathcal E(W)\Phi=D\mathcal E(W)\bar\Phi\) with a fixed point \(\bar\Phi\), and this is \(0\) because \(DE_m(f)=0\). So \(W\) solves (BS).

By [Caz], Theorem 8.1.1, \(W\in W^{3,q}\) for \(2\le q<\infty\) and \(W,\nabla W\) decay exponentially. So we may multiply (BS) by \(\overline W\) and by \(x\cdot\nabla\overline W\): \(\int|\nabla W|^2+\int|W|^2=\int|W|^{p+1}\), \(\frac{d-2}2\int|\nabla W|^2+\frac d2\int|W|^2=\frac d{p+1}\int|W|^{p+1}\). Hence \(\int|\nabla W|^2=\frac{d(p-1)}{2(p+1)}\int|W|^{p+1}=\frac2{p+1}\int|W|^{p+1}\) and \(\mathcal E(W)=\frac12M(W)\). ∎

### 5.3 A Sobolev inequality which is uniform in \(m\)

**Lemma 5.2.** *There is \(C_0=C_0(d)\) such that for all \(m\ge1\) and \(f\in H_m\)*

\[ \frac1m\int_{\mathbb H}|f|^{p+1}\rho\,d\rho dz\le C_0\|f\|_m^{p+1}. \tag{5.3}\]

*Proof.* For \(k=0,1,2,\dots\) let \(S_k=(k,k+1)\times\mathbb R^{d-2}\) and let \(A_k\) be the part of \(\|f\|_m^2\) which comes from \(S_k\), so \(\sum A_k=\|f\|_m^2\).

*\(k\ge1\).* Put \(X=k/m\). On \(S_k\) we have \(k\le\rho\le2k\), so

\[ \int_{S_k}(|\nabla f|^2+f^2)d\rho dz\le\frac mkA_k=\frac{A_k}X,\qquad \int_{S_k}f^2d\rho dz\le\frac{2A_k}{X+X^{-1}}\le2\min(X,X^{-1})A_k; \]

for the second estimate note \(\frac1m(1+\frac{m^2}{\rho^2})\rho=\frac\rho m+\frac m\rho\ge X+\frac1{2X}\ge\frac12(X+X^{-1})\). The Gagliardo–Nirenberg inequality on the slab \((0,1)\times\mathbb R^{n-1}\) (dimension \(n=d-1\)) is

\[ \int|g|^{p+1}\le C\Big(\int|\nabla g|^2+g^2\Big)^{\frac{d-1}d}\Big(\int g^2\Big)^{\frac3d} . \]

(The exponents are \(\frac{n(p-1)}4=\frac{d-1}d\) and \(\frac{p+1}2-\frac{d-1}d=\frac3d\).) As \(\rho/m\le2X\) on \(S_k\),

\[ \frac1m\int_{S_k}|f|^{p+1}\rho\,d\rho dz\le CX\cdot X^{-\frac{d-1}d}\min(X,X^{-1})^{\frac3d}A_k^{\frac{p+1}2}=CX^{\frac1d}\min(X,X^{-1})^{\frac3d}A_k^{\frac{p+1}2}\le CA_k^{\frac{p+1}2}. \]

*\(k=0\).* Apply the \(d\)-dimensional inequality \(\int|\Phi|^{p+1}\le C(\int|\nabla\Phi|^2+\Phi^2)(\int\Phi^2)^{2/d}\) on \(\{|X|<1\}\times\mathbb R^{d-2}\subset\mathbb R^2\times\mathbb R^{d-2}\) to \(\Phi(X,z)=f(|X|,z)\) (this function is in \(H^1\) by the argument of Lemma 5.1(a)). Since \(\int_{S_0}(|\nabla f|^2+f^2)\rho\le mA_0\) and \(\int_{S_0}f^2\rho\le\int_{S_0}f^2\rho^{-2}\rho\le A_0/m\), we get \(\frac1m\int_{S_0}|f|^{p+1}\rho\le Cm^{-2/d}A_0^{(p+1)/2}\).

Sum over \(k\) and use \(\sum A_k^{(p+1)/2}\le(\sum A_k)^{(p+1)/2}\). ∎

*Consequences.* By (5.3) and Hölder's inequality \(E_m\in C^2(H_m)\), and for \(f_1,f_2\) with \(\|f_i\|_m\le K\), with \(\sigma=\min(1,p-1)=\min(1,\frac4d)\),

\[ |D^2E_m(f_1)[g,h]-D^2E_m(f_2)[g,h]|\le C(K)\|f_1-f_2\|_m^\sigma\|g\|_m\|h\|_m . \tag{5.4}\]

(Use \(\big||a|^{p-1}-|b|^{p-1}\big|\le|a-b|^{p-1}\) if \(p\le2\), and \(\le(p-1)(|a|+|b|)^{p-2}|a-b|\) if \(p>2\).)

### 5.4 Approximate solutions

Let \(\chi\in C_c^\infty((\frac12,3))\), \(0\le\chi\le1\), \(\chi=1\) on \([\frac34,\frac{11}4]\). For a function \(g\) on \(\mathbb R^n\) and \(\tau\in[1,2]\) let

\[ (\mathcal T_\tau g)(\rho,z)=\chi(\rho/m)\,g(\rho-\tau m,z). \]

For \(\frac12\le\rho/m\le3\) the weights satisfy \(\frac12\le\frac\rho m\le3\) and \(1\le1+\frac{m^2}{\rho^2}\le5\). So for \(f\) supported in this region \(\|f\|_m^2\) is equivalent to \(\int(|\nabla f|^2+f^2)d\rho dz\), uniformly in \(m\); and \(\int_{m/2<\rho<3m}g^2d\rho dz\le C\|g\|_m^2\) for all \(g\in H_m\). In the variables \(x=(\rho-\tau m,z)\) we have \(\rho/m=\tau+\varepsilon x_1\), \(m^2/\rho^2=(\tau+\varepsilon x_1)^{-2}\), and \(\chi(\rho/m)=1\) for \(|x_1|\le m/4\). Put

\[ \omega(\tau)=1+\tau^{-2},\quad U_\tau:=U_{\omega(\tau)},\quad L_\tau:=L_{\omega(\tau)},\quad Z_\tau=\mathcal T_\tau U_\tau,\quad\zeta_\tau=\mathcal T_\tau\partial_1U_\tau,\quad h_\tau=-\partial_1U_\tau-2\tau^{-2}x_1U_\tau . \]

**Lemma 5.3.** *Let \(s_0(\tau)=\tau S(\omega(\tau))\). For \(g\in H_m\), and for symmetric \(\Phi\in C^2(\mathbb R^n)\) with \(|\partial^\alpha\Phi(x)|\le Ke^{-c|x|}\), \(|\alpha|\le2\),*

\[ E_m(Z_\tau)=s_0(\tau)+\frac{\varepsilon^2}{2\tau^3}\int x_1^2U_\tau^2\,dx+O(\varepsilon^3), \tag{5.5}\]
\[ DE_m(Z_\tau)g=\varepsilon\int h_\tau(\rho-\tau m,z)\,\chi(\rho/m)\,g\,d\rho dz+O(\varepsilon^2)\|g\|_m, \tag{5.6}\]
\[ D^2E_m(Z_\tau)[\mathcal T_\tau\Phi,g]=\tau\int(L_\tau\Phi)(\rho-\tau m,z)\,\chi(\rho/m)\,g\,d\rho dz+O(\varepsilon)\|g\|_m \tag{5.7}\]

*(in (5.7) the constant depends on \(K,c\)). In particular, since \(L_\tau\partial_1U_\tau=0\),*

\[ D^2E_m(Z_\tau)[\zeta_\tau,g]=O(\varepsilon)\|g\|_m. \tag{5.8}\]

*Proof.* The functions \(U_\tau\), their derivatives and \(\Phi\) decay exponentially, uniformly in \(\tau\in[1,2]\). So the region \(|x_1|>m/4\), where \(\chi\) may differ from \(1\), contributes only \(O(e^{-cm})\) (times \(\|g\|_m\)). For \(|x_1|\le m/4\), \(|\varepsilon x_1|\le\frac14\).

(5.5): \((\tau+\varepsilon x_1)\big(1+(\tau+\varepsilon x_1)^{-2}\big)=\tau+\frac1\tau+\varepsilon x_1(1-\tau^{-2})+\varepsilon^2x_1^2\tau^{-3}+O(\varepsilon^3|x_1|^3)\), and \(\tau+\frac1\tau=\tau\omega(\tau)\). So the integrand of \(E_m(Z_\tau)\) is

\[ (\tau+\varepsilon x_1)\Big[\tfrac12|\nabla U_\tau|^2-\tfrac{U_\tau^{p+1}}{p+1}\Big]+\tfrac12U_\tau^2\Big[\tau\omega(\tau)+\varepsilon x_1(1-\tau^{-2})+\tfrac{\varepsilon^2x_1^2}{\tau^3}+O(\varepsilon^3|x_1|^3)\Big]; \]

the terms which are odd in \(x_1\) integrate to \(0\).

(5.6): integrating by parts, \(DE_m(Z_\tau)g=\int[-\Delta Z_\tau-\frac1\rho\partial_\rho Z_\tau+(1+\frac{m^2}{\rho^2})Z_\tau-Z_\tau^p]\,g\,\frac\rho m\,d\rho dz\). Where \(\chi=1\) the bracket is \(-\frac1\rho\partial_1U_\tau+(\frac{m^2}{\rho^2}-\tau^{-2})U_\tau\). Multiplied by \(\frac\rho m=\tau+\varepsilon x_1\) it is

\[ -\varepsilon\partial_1U_\tau+\big[(\tau+\varepsilon x_1)^{-1}-\tau^{-2}(\tau+\varepsilon x_1)\big]U_\tau=\varepsilon h_\tau+O(\varepsilon^2x_1^2U_\tau). \]

(5.7): in the same way, where \(\chi=1\) the factor of \(g\) is \((\tau+\varepsilon x_1)(-\Delta\Phi+\Phi-pU_\tau^{p-1}\Phi)+(\tau+\varepsilon x_1)^{-1}\Phi-\varepsilon\partial_1\Phi=\tau L_\tau\Phi+O\big(\varepsilon(1+|x_1|)(|\Delta\Phi|+|\nabla\Phi|+|\Phi|)\big)\). ∎

*The function \(s_0\).* By (5.1),

\[ s_0(\tau)=\frac{b_1}3\,\tau\,(1+\tau^{-2})^{3/2}=\frac{b_1}3\big(\tau^{2/3}+\tau^{-4/3}\big)^{3/2}. \]

\(\tau^{2/3}+\tau^{-4/3}\) is strictly decreasing for \(\tau<\sqrt2\) and strictly increasing for \(\tau>\sqrt2\). So on \([1,2]\) \(s_0\) has a unique minimum point, \(\tau=\sqrt2\), in the interior. There \(\omega=\frac32\), and with \(U=U_{3/2}\) and \(b=\int U^2\)

\[ s_0(\sqrt2)=\sqrt2\,S(\tfrac32)=\frac b{\sqrt2}. \tag{5.9}\]

### 5.5 Uniform invertibility

Let \(\zeta_\tau^\perp=\{f\in H_m:\langle f,\zeta_\tau\rangle_m=0\}\), let \(\Pi_\tau\) be the orthogonal projection of \(H_m\) onto \(\zeta_\tau^\perp\), and let \(\mathcal L_\tau:H_m\to H_m\) be the self-adjoint operator with \(\langle\mathcal L_\tau f,g\rangle_m=D^2E_m(Z_\tau)[f,g]\). We have \(c\le\|\zeta_\tau\|_m\le C\), since \(\|\zeta_\tau\|_m^2=\tau\int(|\nabla\partial_1U_\tau|^2+\omega(\tau)(\partial_1U_\tau)^2)+O(\varepsilon)\).

**Lemma 5.4.** *There are \(m_1\) and \(\kappa>0\) such that for \(m\ge m_1\), \(\tau\in[1,2]\) the operator \(\mathcal A_\tau=\Pi_\tau\mathcal L_\tau|_{\zeta_\tau^\perp}\) is an isomorphism of \(\zeta_\tau^\perp\) and \(\|\mathcal A_\tau^{-1}\|\le1/\kappa\).*

*Proof.* \(\mathcal A_\tau\) is self-adjoint, so it is enough to show \(\|\mathcal A_\tau f\|_m\ge\kappa\|f\|_m\) on \(\zeta_\tau^\perp\). If this is false, there are \(m_j\to\infty\), \(\tau_j\to\tau_*\in[1,2]\), \(f_j\in\zeta_{\tau_j}^\perp\subset H_{m_j}\) with \(\|f_j\|_{m_j}=1\) and \(\|\mathcal A_{\tau_j}f_j\|_{m_j}\to0\). For every \(g\in H_{m_j}\) we write \(g=\Pi g+\beta\zeta_{\tau_j}\) with \(|\beta|\le C\|g\|\) and use (5.8):

\[ \big|D^2E_{m_j}(Z_{\tau_j})[f_j,g]\big|\le o(1)\,\|g\|_{m_j}\qquad\text{uniformly in }g\in H_{m_j}. \tag{5.10}\]

Let \(v_j(x)=f_j(\tau_jm_j+x_1,z)\) for \(|x_1|\le m_j/4\). These functions are bounded in \(H^1(\{|x_1|\le m_j/4\})\). For a subsequence \(v_j\to v\) weakly in \(H^1_{loc}(\mathbb R^n)\) and strongly in \(L^2_{loc}(\mathbb R^n)\), where \(v\in H^1(\mathbb R^n)\) is symmetric. For a symmetric \(\varphi\in C_c^\infty(\mathbb R^n)\) take \(g(\rho,z)=\varphi(\rho-\tau_jm_j,z)\) in (5.10). On the support of \(g\), \(\rho/m_j\to\tau_*\) and \(Z_{\tau_j}\to U_{\tau_*}\) uniformly, so in the limit

\[ \tau_*\int\big[\nabla v\cdot\nabla\varphi+\omega(\tau_*)v\varphi-pU_{\tau_*}^{p-1}v\varphi\big]dx=0 . \]

As \(v\) is symmetric, this holds for all \(\varphi\in C_c^\infty\). So \(L_{\tau_*}v=0\), and by (G2) \(v=\beta\,\partial_1U_{\tau_*}\). Because the \(\zeta_{\tau_j}\) are exponentially localised, uniformly in \(j\), we may pass to the limit in \(0=\langle f_j,\zeta_{\tau_j}\rangle_{m_j}\) and get \(0=\tau_*\beta\int(|\nabla\partial_1U_{\tau_*}|^2+\omega(\tau_*)(\partial_1U_{\tau_*})^2)\), so \(\beta=0\), \(v=0\).

Now take \(g=f_j\) in (5.10): \(1=\|f_j\|_{m_j}^2=\frac p{m_j}\int Z_{\tau_j}^{p-1}f_j^2\rho\,d\rho dz+o(1)\le C\int_{|x_1|\le m_j/4}U_{\tau_j}^{p-1}v_j^2dx+o(1)\). \(U_{\tau_j}^{p-1}\) is small outside a large ball, uniformly in \(j\); \(v_j\) is bounded in \(L^2\) and \(v_j\to0\) in \(L^2_{loc}\). So the right side tends to \(0\), a contradiction. ∎

### 5.6 Reduction to one parameter, and a critical point

In the rest of the proof \(\|\cdot\|=\|\cdot\|_m\) and \(\nabla E_m\) is the gradient with respect to \(\langle\cdot,\cdot\rangle_m\).

**Lemma 5.5.** *There are \(r_0>0\), \(C_2\) and \(m_1\) such that for \(m\ge m_1\), \(\tau\in[1,2]\) there is exactly one \(\varphi_\tau\in\zeta_\tau^\perp\) with \(\|\varphi_\tau\|\le r_0\) and*

\[ \nabla E_m(Z_\tau+\varphi_\tau)=\lambda_\tau\zeta_\tau\qquad\text{for some }\lambda_\tau\in\mathbb R. \tag{5.11}\]

*Moreover \(\|\varphi_\tau\|\le C_2\varepsilon\), and \(\tau\mapsto(\varphi_\tau,\lambda_\tau)\) is continuous on \([1,2]\) and \(C^1\) on \((1,2)\).*

*Proof.* Write \(\nabla E_m(Z_\tau+\varphi)=\nabla E_m(Z_\tau)+\mathcal L_\tau\varphi+\mathcal N_\tau(\varphi)\). By (5.4), \(\|\mathcal N_\tau(\varphi)-\mathcal N_\tau(\psi)\|\le C(\|\varphi\|+\|\psi\|)^\sigma\|\varphi-\psi\|\) for \(\|\varphi\|,\|\psi\|\le1\), and \(\mathcal N_\tau(0)=0\). By (5.6), \(\|\nabla E_m(Z_\tau)\|\le C\varepsilon\). (5.11) is equivalent to the fixed point equation \(\varphi=-\mathcal A_\tau^{-1}\Pi_\tau(\nabla E_m(Z_\tau)+\mathcal N_\tau(\varphi))\). If \(r_0\) is small and then \(m\) is large, the right side is a contraction with constant \(\frac12\) of the ball \(\{\varphi\in\zeta_\tau^\perp:\|\varphi\|\le r_0\}\) into itself; its fixed point satisfies \(\|\varphi_\tau\|\le2\kappa^{-1}C\varepsilon\).

For fixed \(m\), \(\tau\mapsto Z_\tau\) and \(\tau\mapsto\zeta_\tau\) are \(C^1\) maps into \(H_m\), because \(Z_\tau(\rho,z)=\chi(\rho/m)U_{\omega(\tau)}(\rho-\tau m,z)\). So \(\mathcal F(\tau,\varphi,\lambda)=(\nabla E_m(Z_\tau+\varphi)-\lambda\zeta_\tau,\langle\varphi,\zeta_\tau\rangle_m)\) is a \(C^1\) map into \(H_m\times\mathbb R\) (defined also for \(\tau\) in a neighbourhood of \([1,2]\)). Its derivative with respect to \((\varphi,\lambda)\) at a zero is \((\psi,\nu)\mapsto(D^2E_m(Z_\tau+\varphi_\tau)\psi-\nu\zeta_\tau,\langle\psi,\zeta_\tau\rangle_m)\), with \(D^2E_m\) read as an operator. If we replace \(D^2E_m(Z_\tau+\varphi_\tau)\) by \(\mathcal L_\tau\), this map is invertible with a bound for the inverse which is uniform in \(m,\tau\), by Lemma 5.4; the difference is \(O(\varepsilon^\sigma)\) by (5.4). So it is invertible for large \(m\), and the implicit function theorem together with the uniqueness of \(\varphi_\tau\) in the ball gives the regularity. ∎

Let \(s(\tau)=E_m(Z_\tau+\varphi_\tau)\), \(1\le\tau\le2\). By Taylor's formula and (5.4)

\[ s(\tau)=E_m(Z_\tau)+DE_m(Z_\tau)\varphi_\tau+\tfrac12\langle\mathcal L_\tau\varphi_\tau,\varphi_\tau\rangle_m+O(\varepsilon^{2+\sigma}). \]

The scalar product of (5.11) with \(\varphi_\tau\) gives \(\langle\mathcal L_\tau\varphi_\tau,\varphi_\tau\rangle_m=-DE_m(Z_\tau)\varphi_\tau+O(\varepsilon^{2+\sigma})\). So

\[ s(\tau)=E_m(Z_\tau)+\tfrac12DE_m(Z_\tau)\varphi_\tau+O(\varepsilon^{2+\sigma})=s_0(\tau)+O(\varepsilon^2). \tag{5.12}\]

**Lemma 5.6.** *For \(m\ge m_1\) let \(\tau_m\) be a minimum point of \(s\) on \([1,2]\). Then \(\tau_m\to\sqrt2\) as \(m\to\infty\), and for large \(m\) the function \(R_m:=Z_{\tau_m}+\varphi_{\tau_m}\) satisfies \(DE_m(R_m)=0\).*

*Proof.* By (5.12) \(s\to s_0\) uniformly on \([1,2]\), and \(\sqrt2\) is the unique minimum point of \(s_0\) on \([1,2]\). So \(\tau_m\to\sqrt2\), and for large \(m\) \(\tau_m\in(1,2)\), \(s'(\tau_m)=0\). By (5.11) and by differentiating \(\langle\zeta_\tau,\varphi_\tau\rangle_m=0\),

\[ s'(\tau)=\lambda_\tau\langle\zeta_\tau,\partial_\tau Z_\tau+\partial_\tau\varphi_\tau\rangle_m=\lambda_\tau\big(\langle\zeta_\tau,\partial_\tau Z_\tau\rangle_m-\langle\partial_\tau\zeta_\tau,\varphi_\tau\rangle_m\big). \]

Here \(\partial_\tau Z_\tau=-m\zeta_\tau+\mathcal T_\tau(\partial_\tau U_\tau)\) and \(\partial_\tau\zeta_\tau=-m\mathcal T_\tau(\partial_1^2U_\tau)+\mathcal T_\tau(\partial_\tau\partial_1U_\tau)\). So the bracket is \(-m\|\zeta_\tau\|^2+O(1)+O(m)O(\varepsilon)=-m\|\zeta_\tau\|^2+O(1)\), which is not \(0\) for large \(m\). Hence \(\lambda_{\tau_m}=0\). ∎

### 5.7 The energy up to order \(\varepsilon^2\)

Let \(\omega=\frac32\), \(U=U_{3/2}\), \(L=L_{3/2}=-\Delta+\frac32-pU^{p-1}\), \(h=h_{\sqrt2}=-\partial_1U-x_1U\).

**Lemma 5.7.** \(\Psi:=\frac{x_1}6\big(dU+x\cdot\nabla U\big)\) *satisfies \(L\Psi=h\).*

*Proof.* We keep \(\omega\) general for a moment. \(LU=-(p-1)U^p\). Since \(\Delta(x\cdot\nabla U)=x\cdot\nabla\Delta U+2\Delta U\) and \(x\cdot\nabla(-\Delta U+\omega U-U^p)=0\), \(L(x\cdot\nabla U)=-2\Delta U=2U^p-2\omega U\). So \(V=\frac16(dU+x\cdot\nabla U)\) satisfies, with \(d(p-1)=4\), \(LV=\frac16(-4U^p+2U^p-2\omega U)=-\frac13(U^p+\omega U)\). For radial \(U\), with \(r=|x|\): \(\partial_1(x\cdot\nabla U)=\frac{x_1}r(rU')'=\frac{x_1}r(U'+rU'')\) and \(rU''=r(\omega U-U^p)-(n-1)U'\), so \(\partial_1(x\cdot\nabla U)=(2-n)\partial_1U+x_1(\omega U-U^p)\), and \(\partial_1V=\frac16\big[(d+2-n)\partial_1U+x_1(\omega U-U^p)\big]=\frac12\partial_1U+\frac16x_1(\omega U-U^p)\) because \(n=d-1\). Hence

\[ L(x_1V)=x_1LV-2\partial_1V=-\tfrac13x_1(U^p+\omega U)-\partial_1U-\tfrac13x_1(\omega U-U^p)=-\partial_1U-\tfrac{2\omega}3x_1U. \]

For \(\omega=\frac32\) this is \(h\). ∎

**Lemma 5.8.** *Let \(\tau=\tau_m\) or \(\tau=\sqrt2\). Then*

\[ s(\tau)=s_0(\tau)+\frac{\varepsilon^2}{\sqrt2}\,\Sigma+o(\varepsilon^2),\qquad\Sigma=\frac14\int x_1^2U^2dx-\frac12\int h\Psi\,dx. \tag{5.13}\]

*Proof.* In both cases \(\tau\to\sqrt2\) as \(m\to\infty\). So \(U_\tau\to U\), \(h_\tau\to h\), \(L_\tau\Psi\to L\Psi=h\) in \(L^2(\mathbb R^n)\). By (5.6) and (5.7), for \(g\in H_m\),

\[ DE_m(Z_\tau)g=\varepsilon\int h\chi g+o(\varepsilon)\|g\|,\qquad D^2E_m(Z_\tau)[\mathcal T_\tau\Psi,g]=\tau\int h\chi g+o(1)\|g\| \]

(\(h\) taken at \((\rho-\tau m,z)\)). Put \(\varphi^*=-\frac\varepsilon\tau\mathcal T_\tau\Psi\). Then \(\|\varphi^*\|=O(\varepsilon)\) and \(\|\mathcal L_\tau\varphi^*+\nabla E_m(Z_\tau)\|=o(\varepsilon)\). Write \(\varphi^*=\Pi_\tau\varphi^*+\beta\zeta_\tau\), \(\beta=O(\varepsilon)\). By (5.8), \(\|\mathcal L_\tau\beta\zeta_\tau\|=O(\varepsilon^2)\). By (5.11), \(\mathcal A_\tau\varphi_\tau=-\Pi_\tau\nabla E_m(Z_\tau)+O(\varepsilon^{1+\sigma})\). So \(\mathcal A_\tau(\varphi_\tau-\Pi_\tau\varphi^*)=o(\varepsilon)\), and Lemma 5.4 gives

\[ \varphi_\tau=\varphi^*-\beta\zeta_\tau+o(\varepsilon)\ \text{ in }H_m. \]

Next, \(DE_m(Z_\tau)\zeta_\tau=\varepsilon\int h\,\partial_1U\,dx+o(\varepsilon)=o(\varepsilon)\), since \(\int h\,\partial_1U=\int(L\Psi)\partial_1U=\int\Psi\,L\partial_1U=0\). Therefore

\[ DE_m(Z_\tau)\varphi_\tau=DE_m(Z_\tau)\varphi^*+o(\varepsilon^2)=-\frac{\varepsilon^2}{\sqrt2}\int h\Psi\,dx+o(\varepsilon^2). \]

Insert this and (5.5) (with \(\frac1{2\tau^3}\to\frac1{4\sqrt2}\)) in (5.12). ∎

*Conclusion of this step.* By minimality \(s(\tau_m)\le s(\sqrt2)=s_0(\sqrt2)+\frac{\varepsilon^2}{\sqrt2}\Sigma+o(\varepsilon^2)\). On the other hand \(s(\tau_m)=s_0(\tau_m)+\frac{\varepsilon^2}{\sqrt2}\Sigma+o(\varepsilon^2)\ge s_0(\sqrt2)+\frac{\varepsilon^2}{\sqrt2}\Sigma+o(\varepsilon^2)\). With (5.9),

\[ E_m(R_m)=s(\tau_m)=\frac1{\sqrt2}\Big(b+\frac\Sigma{m^2}\Big)+o\Big(\frac1{m^2}\Big). \tag{5.14}\]

### 5.8 \(\Sigma\ge b/12>0\)

Let \(a=\int x_1^2U^2\), \(b=\int U^2\), \(e=\frac1n\int|x|^2|\nabla U|^2=\int x_1^2U'(|x|)^2dx\). The four terms of \(\int h\Psi=\frac16\int(-\partial_1U-x_1U)\,x_1(dU+x\cdot\nabla U)\) are

\[ -\tfrac d6\int x_1U\partial_1U=\tfrac d{12}b,\qquad-\tfrac16\int x_1\partial_1U\,(x\cdot\nabla U)=-\tfrac e6,\qquad-\tfrac d6\int x_1^2U^2=-\tfrac d6a, \]
\[ -\tfrac16\int x_1^2U\,x\cdot\nabla U=-\tfrac1{12}\int x_1^2\,x\cdot\nabla(U^2)=\tfrac{n+2}{12}a=\tfrac{d+1}{12}a . \]

So \(\int h\Psi=\frac d{12}b-\frac{d-1}{12}a-\frac e6\) and

\[ \Sigma=\frac{d+5}{24}\,a-\frac d{24}\,b+\frac e{12}. \tag{5.15}\]

*Two elementary inequalities.* (Heisenberg) \(b=-2\int x_1U\partial_1U\le2a^{1/2}(\int(\partial_1U)^2)^{1/2}\), and \(\int(\partial_1U)^2=\frac b2\) by (5.1) with \(\omega=\frac32\). So \(a\ge\frac b2\). (Hardy) \(nb=-2\int U\,x\cdot\nabla U\le2b^{1/2}(ne)^{1/2}\), so \(e\ge\frac n4b=\frac{d-1}4b\). Therefore

\[ \Sigma\ge\Big(\frac{d+5}{48}-\frac{2d}{48}+\frac{d-1}{48}\Big)b=\frac b{12}. \]

### 5.9 Mass asymptotics and positivity

By Lemma 5.6, Lemma 5.1(b) and (5.14), \(W_m=e^{im\theta}R_m\) is a bound state for large \(m\) (\(R_m\ne0\), because \(\|Z_\tau\|\ge c\) and \(\|\varphi_\tau\|\le C\varepsilon\)), and

\[ M(W_m)=4\pi mE_m(R_m)=2\sqrt2\,\pi\,b\,m+\frac{2\sqrt2\,\pi\,\Sigma}m+o\Big(\frac1m\Big). \]

So \(c_d=2\sqrt2\,\pi b\), \(c_d'=2\sqrt2\,\pi\Sigma\ge c_d/12\).

*Positivity.* Let \(R^-=\max(-R_m,0)\in H_m\). As \(Z_\tau\ge0\), \(0\le R^-\le|\varphi_{\tau_m}|\). From \(DE_m(R_m)R^-=0\) we get \(\|R^-\|^2=\frac1m\int(R^-)^{p+1}\rho\,d\rho dz\). By (5.3) the right side is \(\le C_0\|R^-\|^{p+1}\), so \(R^-=0\) or \(\|R^-\|\ge C_0^{-1/(p-1)}\). It is also \(\le\frac1m\int|\varphi_{\tau_m}|^{p+1}\rho\le C_0(C_2\varepsilon)^{p+1}\to0\). So \(R^-=0\) for large \(m\). Thus \(R_m\ge0\), \(R_m\ne0\); \(R_m\) is of class \(C^2\) for \(\rho>0\) (Theorem 8.1.1 of [Caz]) and satisfies \(-\Delta R_m-\frac1\rho\partial_\rho R_m+(1+\frac{m^2}{\rho^2})R_m=R_m^p\ge0\), so \(R_m>0\) for \(\rho>0\) by the strong maximum principle.

### 5.10 \(W_m\in\mathcal S(\mathbb R^d)\) if \(2m/d\) is an integer

Let \(\kappa=2m/d\in\mathbb N\), \(R=R_m\), \(W=W_m\). By [Caz], Theorem 8.1.1, \(W\) is bounded and \(|W|+|\nabla W|\le Ce^{-c|x|}\) (here \(C,c\) depend on \(m\)). Put

\[ v(Y,z)=|Y|^{-m}R(|Y|,z),\qquad(Y,z)\in\mathbb R^{2m+2}\times\mathbb R^{d-2},\ Y\ne0. \]

*The equation of \(v\).* With \(R=\rho^mv\) we have \(R_{\rho\rho}+\frac1\rho R_\rho-\frac{m^2}{\rho^2}R=\rho^m(v_{\rho\rho}+\frac{2m+1}\rho v_\rho)\), and \(R^p=\rho^m\rho^{4m/d}v^p\). So for \(Y\ne0\)

\[ -\Delta v+v=|Y|^{2\kappa}v^p=\mathcal V v,\qquad\mathcal V:=|Y|^{2\kappa}v^{p-1}=R^{p-1}=|W|^{p-1}, \tag{5.16}\]

where \(\Delta\) is the Laplacian of \(\mathbb R^{2m+2}\times\mathbb R^{d-2}\), and \(|Y|^{2\kappa}\) is a polynomial in \(Y\). \(v\in H^1\): \(\int v^2\rho^{2m+1}=\int R^2\rho\), and \(|\nabla v|^2\rho^{2m+1}\le2(|\nabla R|^2+m^2R^2/\rho^2)\rho\). The set \(\{Y=0\}\) has codimension \(2m+2\ge4\), so \(v\in H^1(\mathbb R^{2m+2}\times\mathbb R^{d-2})\) and (5.16) holds weakly in the whole space (cut-offs \(\eta(|Y|/\delta)\) have \(\|\nabla[\eta(|Y|/\delta)]\|_{L^2(K)}\to0\) on compact sets \(K\)).

*Smoothness.* \(\mathcal V\) is bounded, so \(v\) is locally bounded, \(v\in W^{2,q}_{loc}\) for all \(q<\infty\), \(v\in C^{1,\alpha}\). \(v\ge0\), \(v\neq0\), so \(v>0\) everywhere by the strong maximum principle (Harnack inequality). Then \(v^p\) is as smooth as \(v\), and by Schauder estimates and induction \(v\in C^\infty(\mathbb R^{2m+2}\times\mathbb R^{d-2})\). Since \(v\) depends on \(Y\) only through \(|Y|\),

\[ W(x_1,x_2,z)=(x_1+ix_2)^m\,v\big((x_1,x_2,0,\dots,0),z\big), \tag{5.17}\]

so \(W\in C^\infty(\mathbb R^d)\).

*Decay.* Let \(\xi_0=(Y_0,z_0)\) and \(\tilde v=v/v(\xi_0)\). By (5.16) with bounded \(\mathcal V\) and the Harnack inequality, \(C^{-1}\le\tilde v\le C\) in the ball \(B_1(\xi_0)\), with \(C\) independent of \(\xi_0\). There \(-\Delta\tilde v+\tilde v=a(Y)\tilde v^p\), \(a(Y)=|Y|^{2\kappa}v(\xi_0)^{p-1}\). All derivatives of \(a\) are bounded in \(B_1(\xi_0)\), uniformly in \(\xi_0\): if \(|Y_0|\ge2\), then \(|\partial^\alpha|Y|^{2\kappa}|\le C_\alpha|Y|^{2\kappa}\) and \(|Y|^{2\kappa}v(\xi_0)^{p-1}\le C\mathcal V(\xi)\le C\); if \(|Y_0|\le2\), then \(v(\xi_0)\le C\|v\|_{L^2}\) by local boundedness for (5.16). Interior elliptic estimates give \(|\partial^\alpha\tilde v(\xi_0)|\le C_\alpha\), that is \(|\partial^\alpha v|\le C_\alpha v\) in the whole space. Finally \(v\) decays exponentially: \(v\le R\) for \(|Y|\ge1\), and for \(|Y|\le1\) \(v(Y,z)\le Cv(Y',z)\) with \(|Y'|=1\) by Harnack. So all derivatives of \(v\), and by (5.17) all derivatives of \(W\), decay exponentially: \(W\in\mathcal S(\mathbb R^d)\). This completes the proof of Theorem 1. ∎

**Remark 5.9.** If \(2m/d\) is not an integer, \(W_m\) still belongs to \(W^{3,q}\), \(2\le q<\infty\), with exponential decay of \(W_m,\nabla W_m\) ([Caz], Theorem 8.1.1), so Proposition 2.1 applies with \(u_W\in C((-\infty,0);\Sigma)\).

**Remark 5.10.** For \(d=2\): \(U=\sqrt3\operatorname{sech}(\sqrt{3/2}\,x)\), \(b=2\sqrt6\), \(c_2=2\sqrt2\,\pi\cdot2\sqrt6=8\sqrt3\,\pi\), in agreement with Theorem 2; (5.15) gives \(c_2'=5.5378\ldots\), which is between \(c_2/12=3.62\ldots\) and the bound \(8\sqrt3\,\pi/3=14.51\ldots\) from Theorem 2.

---

## 6. Theorem 3: explicit examples (computer-assisted)

This section is independent of Sections 4 and 5. The programs, the data and three detailed texts with all lemmas and proofs are in the folder `cert/`: `CERT.md` for part (a), `CERT_VORTEX.md` for part (b), `CERT_d34.md` and `METHOD_d34_second.md` for part (c). For each part there are two programs which use different arithmetic and different error estimates, and each program alone proves the statement. Here is the complete argument for the first program of part (a); after it we describe what is different in parts (b) and (c).

### 6.1 Part (a): radial states, \(d=2\)

For \(\beta\in\mathbb R\) let \(u_\beta\) be the solution of

\[ u''+\frac{u'}r-u+u^3=0\ (r>0),\qquad u(0)=\beta,\ u'(0)=0, \tag{6.1}\]

and \(\mathcal H=\frac12u'^2-\frac12u^2+\frac14u^4\). Then \(\mathcal H'=-u'^2/r\le0\); since \(\mathcal H=\frac12u'^2+\frac14(u^2-1)^2-\frac14\), \(u_\beta\) exists on \([0,\infty)\). \(u_\beta(r),u'_\beta(r)\) are continuous in \((\beta,r)\). If \(\beta\ne0\), \(u\) and \(u'\) have no common zero; so zeros are simple, and \(\mathcal H>0\) at a zero.

**Lemma 6.1.** *Let \(k\ge0\), \(0<\beta_-<\beta_+\), \(B=[\beta_-,\beta_+]\), \(0<r_1\le r_-,r_+\). Assume*

*(A) for all \(\beta\in B\): \(u_\beta\) has exactly \(k\) zeros in \((0,r_1]\), \(0<|u_\beta(r_1)|<1\), \(u_\beta(r_1)u'_\beta(r_1)<0\);*

*(B) \(u_{\beta_-}\) has exactly \(k\) zeros in \((0,r_-]\) and \(\mathcal H_{\beta_-}(r_-)<0\);  (C) \(u_{\beta_+}\) has at least \(k+1\) zeros in \((0,r_+]\).*

*Then for some \(\beta^*\in(\beta_-,\beta_+)\) the function \(u=u_{\beta^*}\) has exactly \(k\) zeros, \(W(x)=u(|x|)\in\mathcal S(\mathbb R^2)\) solves (BS), and with \(\kappa=(1-\frac12u(r_1)^2)^{1/2}\)*

\[ 0<\int_{r_1}^\infty u^2r\,dr\le u(r_1)^2\Big(\frac{r_1}{2\kappa}+\frac1{4\kappa^2}\Big). \tag{6.2}\]

*Proof.* The sign \(\sigma\) of \(u_\beta(r_1)\) is constant on \(B\). Let \(w_\beta=\sigma u_\beta\) and \(T(\beta)=\sup\{R>r_1:w_\beta>0,\,w_\beta'<0\text{ on }[r_1,R]\}\in(r_1,\infty]\). If \(T=T(\beta)<\infty\), exactly one of \(w_\beta(T)\), \(w'_\beta(T)\) is \(0\). So \(B\) is the disjoint union of \(\mathcal Z=\{T<\infty,w_\beta(T)=0>w_\beta'(T)\}\), \(\mathcal N=\{T<\infty,w_\beta(T)>0=w_\beta'(T)\}\), \(\mathcal D=\{T=\infty\}\).

\(\mathcal Z\) is open in \(B\) (for \(\beta_0\in\mathcal Z\) and small \(\epsilon>0\): \(w'_{\beta_0}<0\) on \([r_1,T+\epsilon]\), \(w_{\beta_0}(T+\epsilon)<0\), and this persists for \(\beta\) near \(\beta_0\)). \(\mathcal N\) is open in \(B\): for \(\beta_0\in\mathcal N\), \(0<w(T)<1\), so \(w''(T)=w(T)-w(T)^3>0\), hence \(w>0\) on \([r_1,T+\epsilon]\) and \(w'(T+\epsilon)>0\), which persists. If \(\beta\in\mathcal N\), then \(\mathcal H_\beta(T)=\frac14w(T)^2(w(T)^2-2)<0\), so \(u_\beta\) has no zero after \(r_1\). If \(\beta\in\mathcal D\), then \((rw')'=r(w-w^3)>0\) on \([r_1,\infty)\), so \(rw'\) increases to a limit \(c\le0\); \(c<0\) would give \(w\to-\infty\); so \(rw'\to0\). \(w\) decreases to a limit \(l\in[0,1)\); \(l>0\) would give \((rw')'\ge\mu r\) with \(\mu>0\), impossible. So \(w,w'\to0\) and \(\mathcal H_\beta\ge0\).

By (A), (C) and what we have shown, \(\beta_+\in\mathcal Z\). By (A), (B), \(u_{\beta_-}\) has no zero after \(r_1\), and \(\mathcal H_{\beta_-}<0\) at \(r_-\), so \(\beta_-\in\mathcal N\). As \(B\) is connected, \(\mathcal D\neq\emptyset\); let \(\beta^*\in\mathcal D\). For \(u=u_{\beta^*}\), \(\mathcal H\ge0\) gives \(w'^2\ge w^2(1-\frac12w^2)\ge\kappa^2w^2\) on \([r_1,\infty)\), so \(w(r)\le w(r_1)e^{-\kappa(r-r_1)}\) and (6.2) follows. \(-rw'=\int_r^\infty s(w-w^3)ds\) gives the decay of \(w'\), and the equation that of all derivatives. \(W\) is smooth at \(0\), since \(u\) is there a convergent power series in \(r^2\) (Lemma 6.2). ∎

**Lemma 6.2 (first step).** *Let \(a_0=\beta\), \(a_{j+1}=(a_j-c_j)/(4(j+1)^2)\), \(b_j=\sum_{i\le j}a_ia_{j-i}\), \(c_j=\sum_{i\le j}a_ib_{j-i}\). If \(C\ge|\beta|\) and \(q\ge\frac14(1+C^2)\), then \(|a_j|\le Cq^j\), \(|b_j|\le C^2(j+1)q^j\), and \(u_\beta(r)=\sum a_jr^{2j}\) for \(r<q^{-1/2}\). If \(qh^2<\frac12\), \(u_\beta\) has no zero in \([0,h]\).*

**Lemma 6.3 (Taylor steps).** *Let \(\varrho>0\) and let \(u\) solve (6.1) near \(\varrho\) with \(u(\varrho)=a_0\), \(u'(\varrho)=a_1\). Let \(a_{-1}=c_{-1}=0\), \(b_j,c_j\) as above, and*

\[ a_{j+2}=\frac{a_j-c_j+(a_{j-1}-c_{j-1})/\varrho-(j+1)^2a_{j+1}/\varrho}{(j+1)(j+2)}\quad(j\ge0). \]

*If \(|a_0|\le C\), \(|a_1|\le Cq\) and \(\big(q^{-2}+\varrho^{-1}q^{-3}\big)\frac{1+C^2}2+\frac1{\varrho q}\le1\), then \(|a_j|\le Cq^j\), \(|b_j|\le C^2(j+1)q^j\) for all \(j\) and \(u(\varrho+t)=\sum a_jt^j\) for \(0\le t<1/q\).*

*Proof of both.* The recursions are (6.1) for power series (multiply (6.1) by \(r\)). The bounds follow by induction from \(\#\{i+l=j\}=j+1\) and \(\#\{i+l+k=j\}=\frac12(j+1)(j+2)\). In Lemma 6.2: \(|a_{j+1}|\le Cq^j\big[\frac1{4(j+1)^2}+\frac{C^2(j+2)}{8(j+1)}\big]\le Cq^j\frac{1+C^2}4\). In Lemma 6.3:

\[ |a_{j+2}|\le\frac{Cq^j+Cq^{j-1}/\varrho}{(j+1)(j+2)}+\frac{C^3q^j+C^3q^{j-1}/\varrho}2+\frac{j+1}{j+2}\cdot\frac{Cq^{j+1}}\varrho\le Cq^{j+2}\Big[\Big(\frac1{q^2}+\frac1{\varrho q^3}\Big)\frac{1+C^2}2+\frac1{\varrho q}\Big]. \]

The last statement of Lemma 6.2: with \(C=|\beta|\), \(|u_\beta(r)-\beta|\le|\beta|\sum_{j\ge1}(qh^2)^j<|\beta|\). ∎

*What is checked.* The remainders of the truncated series for \(u,u'\) and \(\int u^2r\,dr\) are bounded by geometric sums. `verify_arb.py` (python-flint/Arb, 400 bits, degree 100) encloses \(u,u'\), \(\int_0^ru^2s\,ds\) step by step with \(r_1=24\), \(r_\pm=72\), counts zeros (certified signs at the ends of a step and \(u'\ne0\) in the step if \(0\) is in the range of \(u\)), and verifies (A) with the whole interval \([\beta_-,\beta_+]\) as initial value, (B) and (C), for the intervals \((\beta_k^-,\beta_k^+)=(j_k,j_k+1)\cdot10^{-50}\),

\[ \begin{aligned} j_0&=220620086465074607478363406457894019661027452060219,\\ j_1&=333198926658490461678437757786675431799603880206770,\\ j_2&=415009403624616994206414236832183520679637796126080,\\ j_3&=482960282015828974368840362177680934942539248400230. \end{aligned}\]

Lemma 6.1 gives four solutions with \(0,1,2,3\) zeros, and \(2\pi\int_0^{24}u^2r\,dr\) plus (6.2) gives their masses:

\[ 11.70089652455965\ldots,\quad 77.17287927682591\ldots,\quad195.846098404871\ldots,\quad367.36207910755\ldots \]

with the bounds stated in Theorem 3. The solution without zeros is positive, so it is \(Q\) by the uniqueness theorem for positive radial solutions (Kwong; see [CGNT], Section 1). `verify_int.py` proves the same with exact integer arithmetic of Python only and another error estimate (a posteriori bound for the defect of piecewise polynomials, `CERT.md`, Lemma 5). Both programs run in less than one minute. We do not claim that the solutions with \(k\ge1\) zeros are unique. ∎

### 6.2 Part (b): vortex states, \(d=2\)

For \(\alpha>0\) let \(v_\alpha\) be the solution of \(v''+\frac{2m+1}rv'-v+r^{2m}v^3=0\), \(v(0)=\alpha\), \(v'(0)=0\), and \(R_\alpha=r^mv_\alpha\). Then \(e^{im\theta}R_\alpha=(x_1+ix_2)^mv_\alpha(|x|)\) is real-analytic and solves \(-\Delta W+W=|W|^2W\) on \(\mathbb R^2\). The analogue of Lemma 6.1 (`CERT_VORTEX.md`, Lemma 2) is: *let \(J=[\alpha_-,\alpha_+]\), \(r_1>0\); if (A) \(R_\alpha>0\) on \((0,r_1]\), \(R_\alpha(r_1)<1\), \(R'_\alpha(r_1)<0\) for all \(\alpha\in J\); (B) \(R_{\alpha_-}>0\) on \([r_1,r_-]\) and \(R'_{\alpha_-}(r_-)>0\) for some \(r_->r_1\); (C) \(R'_{\alpha_+}<0\) on \([r_1,r_+]\) and \(R_{\alpha_+}(r_+)<0\) for some \(r_+>r_1\); then for some \(\alpha^*\in(\alpha_-,\alpha_+)\) the function \(R=R_{\alpha^*}\) is positive on \((0,\infty)\), decreasing on \([r_1,\infty)\), \(e^{im\theta}R\in\mathcal S(\mathbb R^2)\), and (6.2) holds for \(R\) with \(\kappa=(1-R(r_1)^2)^{1/2}\).* The proof is the same connectedness argument, with the first zero of \(R'_\alpha\) or \(R_\alpha\) after \(r_1\) (the energy \(\mathcal H\) is not monotone here and is not used). The programs verify (A), (B), (C) for intervals \([\alpha_-,\alpha_+]\) of length \(10^{-50}\) and \(r_1\in\{26,28,28,30\}\), and enclose \(2\pi\int_0^{r_1}R^2r\,dr\) for all \(\alpha\in J\):

\[ M(W^{[m]})=48.29834985\ldots,\quad 89.75207171\ldots,\quad132.42338296\ldots,\quad175.50421586\ldots\qquad(m=1,2,3,4). \]

We do not claim that \(W^{[m]}\) is the state \(W_m\) of Theorem 2 (this would follow from the uniqueness theorem of Mizumachi for positive vortex profiles, Differential Integral Equations 18 (2005), Theorem 1.1, which we have seen only as text returned by a search tool).

### 6.3 Part (c): radial states, \(d=3,4\)

The equation is \(u''+\frac{d-1}ru'-u+|u|^{4/d}u=0\), \(u(0)=\beta\), \(u'(0)=0\). Lemma 6.1 holds with \(\mathcal H=\frac12u'^2-\frac12u^2+\frac{|u|^{p+1}}{p+1}\), \(\kappa=(1-\frac2{p+1}|u(r_1)|^{p-1})^{1/2}\) and an obvious change of (6.2) (`CERT_d34.md`, Lemma 2). The new point is that \(|u|^{4/d}u\) is not smooth at the zeros of \(u\). The first program uses polynomial approximations \(P\) of \(u\) and \(Z\) of \(|u|^{4/d}u\) with an a posteriori bound for the defect, steps on which \(u\) has no zero, and at each zero one very short step on which the nonlinear term is simply estimated. The second program uses on each side of a zero \(r_0\) a polynomial in \(|r-r_0|^{1/3}\) (\(d=3\)) or in \(r-r_0\) (\(d=4\)). The intervals for \(\beta\) have length \(10^{-24}\), \(r_1=16\), and

\[ \|Q\|^2=63.783115784\ldots,\ M=473.6964932\ldots,\ 1533.44709\ldots\ (d=3);\qquad \|Q\|^2=408.85688668\ldots,\ M=2894.809972\ldots,\ 10414.23319\ldots\ (d=4). \]

The solutions without zeros are \(Q\), again by uniqueness of positive radial solutions. ∎

---

## 7. Proof of Corollary 5

Merle [Mer] proved: given distinct points \(x_1,\dots,x_k\in\mathbb R^d\) and radial solutions \(Q_1,\dots,Q_k\) of (BS) there is an \(H^1\) solution \(u\) of (NLS) which blows up at a finite time \(T\) with \(\|u(t)\|_{L^2(B(x_i,R))}\to\|Q_i\|\) for all small \(R\) and \(\|u(t)\|_{L^2(\mathbb R^d\setminus\bigcup B(x_i,R))}\to0\) (Theorem, p. 225); "We only need that the functions \(Q_i\) are solutions of Eq. (5) and decrease exponentially at infinity" (Remark 2, p. 225). Hence \(|u(t)|^2dx\rightharpoonup\sum\|Q_i\|^2\delta_{x_i}\) (Corollary 3, p. 227). We use this with \(Q_i\in\{Q\}\cup\{W_m:m\ge m_d\}\); these functions decay exponentially by [Caz], Theorem 8.1.1. So every element of

\[ S=\{\text{finite sums of elements of }\{\|Q\|^2\}\cup\{M_m:m\ge m_d\}\} \]

is the mass of a solution as in Corollary 5. It remains to show that \(S\) meets every interval of length \(\eta\) in some half-line.

Let \(\varepsilon_m=M_m-c_dm\). The numbers \(\Delta_m=M_{m+2}+M_m-2M_{m+1}=\varepsilon_{m+2}+\varepsilon_m-2\varepsilon_{m+1}\) tend to \(0\). They are not \(0\) for all large \(m\): otherwise \(\varepsilon_m\) would be an affine function of \(m\) for large \(m\) which tends to \(0\), so \(\varepsilon_m=0\), but \(\varepsilon_m>0\) for large \(m\). So there is \(m\) with \(0<|\Delta_m|<\eta\), and hence there are \(\alpha,\beta\in S\) with \(0<\alpha-\beta<\eta\). For an integer \(k\ge k_0:=\lceil\beta/(\alpha-\beta)\rceil\), \(k\ge1\), the numbers \((k-i)\beta+i\alpha\), \(0\le i\le k\), belong to \(S\); they run from \(k\beta\) to \(k\alpha\ge(k+1)\beta\) with steps \(\alpha-\beta<\eta\). So \(S\) meets every interval of length \(\eta\) in \([X,\infty)\), \(X=\max(k_0,1)\beta\). ∎

(For \(d=2\) one can use the \(W_m\), \(m\ge1\), of Theorem 2.)

---

## 8. Dimension one, and the refined question

**Proposition 6 (\(d=1\); known).** *Every bound state in dimension one is \(e^{i\gamma}Q(\cdot-x_0)\).* ([Caz], Theorem 8.1.6; [CGNT], Section 1.)

*Proof.* \(W\in C^2\), \(W,W'\to0\) at \(\pm\infty\). \((\operatorname{Im}W'\overline W)'=\operatorname{Im}W''\overline W=0\), so \(\operatorname{Im}W'\overline W=0\); and \(|W'|^2-|W|^2+\frac13|W|^6=0\). If \(W\) vanished at a point, so would \(W'\), and \(W\equiv0\). So \(W=e^{i\gamma(y)}f\) with \(f>0\), \(f^2\gamma'=0\), \(\gamma\) is constant and \(f=Q(\cdot-x_0)\). ∎

So for \(d=1\) the mechanism of this note gives only the mass \(\|Q\|^2\) at one point, and with Merle's theorem \(k\|Q\|^2\) at \(k\) points. There is no contradiction to the question as quoted. In the other direction the following is known for \(d=1\): if \(\|Q\|^2<\|u_0\|^2<\|Q\|^2+\alpha^*\) and \(u\) blows up in finite time, the concentrated mass is exactly \(\|Q\|^2\) ([MR], Theorem 2; for \(N=1\) without the unproved "Spectral Property"). We did not find a proof or a disproof for larger masses in \(d=1\). The next proposition shows what a counterexample would need.

**Pseudo-conformal frame.** If \(u\in C([-1,0);\Sigma)\) solves (NLS), then \(v\) defined by

\[ u(t,x)=|t|^{-d/2}\,v\Big(\frac1{|t|},\frac x{|t|}\Big)e^{-i|x|^2/(4|t|)} \tag{8.1}\]

is a solution \(v\in C([1,\infty);\Sigma)\) of (NLS), and conversely; \(|u(t)|^2dx\) is the image of \(|v(s)|^2dy\), \(s=1/|t|\), under \(y\mapsto y/s\). So for data in \(\Sigma\) the masses concentrated at blow-up are exactly the masses which *global* solutions \(v\) keep in regions \(|y-x_js|=o(s)\) as \(s\to\infty\).

**Proposition 7 (what soliton resolution would give).** *Let \(d\ge1\) and let \(u,v\) be as in (8.1). Assume that there are bound states \(W_1,\dots,W_J\) (\(J\ge0\)), functions \(\lambda_j(s)>0\), \(y_j(s)\in\mathbb R^d\), real functions \(\Theta_j(s,\cdot)\) and \(v_+\in L^2\) with*

\[ \Big\|v(s)-\sum_{j=1}^Jg_j(s)-e^{is\Delta}v_+\Big\|\to0,\qquad g_j(s,y)=e^{i\Theta_j(s,y)}\lambda_j(s)^{-d/2}W_j\Big(\frac{y-y_j(s)}{\lambda_j(s)}\Big), \]

*\(\int|g_j(s)||g_k(s)|dy\to0\) for \(j\ne k\), \(\lambda_j(s)/s\to0\) and \(y_j(s)/s\to x_j\in\mathbb R^d\) as \(s\to\infty\). Then \(|u(t)|^2dx\rightharpoonup\sum_jM(W_j)\delta_{x_j}+|u^*|^2dx\) as \(t\uparrow0\), with some \(u^*\in L^2\). In particular every concentrated mass is a finite sum of masses of bound states, and for \(d=1\) it is an integer multiple of \(\|Q\|^2\).*

*Proof.* Let \(\mathcal P_s\) be the unitary map \(g\mapsto s^{d/2}g(sx)e^{-is|x|^2/4}\) of \(L^2\), so \(u(t)=\mathcal P_sv(s)\). From \(e^{is\Delta}v_+(y)=(4\pi is)^{-d/2}e^{i|y|^2/(4s)}\int e^{-iy\cdot y'/(2s)}e^{i|y'|^2/(4s)}v_+(y')dy'\) we get \(\mathcal P_se^{is\Delta}v_+(x)=(4\pi i)^{-d/2}\int e^{-ix\cdot y'/2}e^{i|y'|^2/(4s)}v_+(y')dy'\), which converges in \(L^2\) to a function \(u^*\). \(|\mathcal P_sg_j|^2dx\) is the image of \(|g_j|^2dy\) under \(y\mapsto y/s\), so it converges to \(M(W_j)\delta_{x_j}\). The mixed terms tend to \(0\): \(\int|\mathcal P_sg_j||\mathcal P_sg_k|=\int|g_j||g_k|\to0\), and \(\int|\mathcal P_sg_j||u^*|\le\|g_j\|\|u^*\|_{L^2(B(x_j,\delta))}+\|\mathcal P_sg_j\|_{L^2(\mathbb R^d\setminus B(x_j,\delta))}\|u^*\|\), where the second term tends to \(0\) for fixed \(\delta\) and the first is small with \(\delta\). ∎

So for \(\Sigma\) data and \(d=1\) a positive answer to the question as quoted would follow from soliton resolution, and a counterexample would need a global solution of the quintic equation with a part which does not disperse and is not a sum of modulated copies of \(Q\) (for example a breather). We could not exclude or construct such a solution. We have no unconditional new result for \(d=1\).

**Refined question.** For \(d\ge2\) the natural form of "quantisation" is: *is every concentrated mass a finite sum of masses of bound states?* This is how the word is used in Raphaël's lecture notes and in Colliander's talk (Section 11). By Proposition 7 it would follow from soliton resolution. Our results are consistent with it and do not decide it. The next remark shows that it is a real restriction, at least for \(d=2\).

**Proposition 8.** *For \(d=2\) the set of masses of all bound states is countable.*

*Proof.* On the real Hilbert space \(\mathsf X=H^1(\mathbb R^2;\mathbb C)\) let \(\mathcal E(W)=\frac12\|W\|_{H^1}^2-\frac14\int|W|^4\), a continuous polynomial. For a critical point \(W_0\), \(D^2\mathcal E(W_0)=I-K\) with \(K\) compact (\(W_0\) is bounded and tends to \(0\) at infinity). By the analytic Lyapunov–Schmidt reduction there are a neighbourhood \(\mathcal O\) of \(W_0\) and a real-analytic function \(g\) near \(0\) in the finite-dimensional space \(\ker D^2\mathcal E(W_0)\) such that to each critical point \(W\in\mathcal O\) of \(\mathcal E\) there belongs a critical point \(\xi\) of \(g\) with \(\mathcal E(W)=g(\xi)\), and \(g(0)=\mathcal E(W_0)\). By the Łojasiewicz inequality \(|g(\xi)-g(0)|^\theta\le C|\nabla g(\xi)|\) near \(0\), so \(\mathcal E(W)=\mathcal E(W_0)\) for all critical points \(W\) in a (smaller) neighbourhood of \(W_0\). As \(\mathsf X\) is separable, countably many such neighbourhoods cover the set of critical points. So \(\mathcal E\) takes only countably many values on it, and \(M(W)=2\mathcal E(W)\) for bound states. ∎

So for \(d=2\) explicit solutions of the form (2.1), and Merle's solutions built on bound states, give only countably many masses. We do not know a solution whose concentrated mass is outside this countable set (closed under finite sums), and we do not know whether the masses form a continuum in any dimension.

---

## 9. What this does and does not settle

**Settled (if the proofs are correct).**

1. *The question as quoted ("whether the concentration of mass is of the form \(k\|Q\|^2\), \(k\in\mathbb Z_+\)") has the answer "no" in every dimension \(d\ge2\)*, even for Schwartz data, one blow-up point, and no residual mass. The unit \(\|Q\|^2\) cannot be repaired by another unit \(q\), nor by finitely many arithmetic progressions. For \(d\ge4\) the set of these masses is even dense modulo every \(q>0\) (Corollary 10).
2. For \(d=2,3,4\) the answer is "no" already for *radial* data (Theorem 3(a), (c); this depends on a computer; for \(d=3,4\) the data are of class \(C^2\) and not Schwartz functions). For \(d=2\) there are explicit examples with angular momentum (Theorem 3(b)).
3. In \(d\ge2\) the total masses that can be concentrated at finitely many points have no gaps of fixed size near infinity (Corollary 5).
4. For \(d=2\) each of these masses is also concentrated by an infinite-dimensional family of solutions which leave a non-trivial regular part \(z^*\) (Theorem 11).

**Not settled.**

1. *Dimension \(d=1\).* The only bound state is \(Q\); see Section 8.
2. *The refined question*: is each concentrated mass a finite sum of masses of bound states? Open in every dimension, for general data.
3. *The conjecture of Merle and Raphaël* asks for finitely many points \(x_i\) with masses \(m_i\in[\|Q\|^2,\infty)\) and strong \(L^2\) convergence outside these points. Our examples are of this type. So they do not contradict it. (A proof for all finite-time \(H^1\) blow-up solutions is announced in the preprint [Zh] of December 2026, which we did not check; that paper says itself that its mass condition "is not an integer-multiple quantization statement".)
4. *Stable or generic blow-up.* We say nothing about the masses concentrated by an open set of data. For \(\|Q\|^2<\|u_0\|^2<\|Q\|^2+\alpha^*\) the concentrated mass is exactly \(\|Q\|^2\) ([MR], for \(N\ge2\) under the Spectral Property). The solutions used here are special solutions; we have not studied their stability. (The family in Theorem 11 is infinite-dimensional, but we do not know whether its data form a set of finite codimension.)
5. *Small masses.* The smallest quotient that occurs in this note is \(4.1277\ldots\) (\(d=2\), \(m=1\)). We say nothing about possible concentrated masses between \(\|Q\|^2\) and this value.
6. *Several bubbles at one point.* We do not know whether, e.g., \(M_m+M_{m'}\) can be concentrated at *one* point. (For \(K\) ground states in \(d=2\), \(K\|Q\|^2\) at one point is a theorem of Martel and Raphaël [MaR].)
7. *Other excited states.* We do not claim that the mass of *every* excited state is different from the integer multiples of \(\|Q\|^2\). There are nonradial real bound states whose masses come arbitrarily close to integer multiples: Musso, Pacard and Wei ([MPW], Theorem 1.2) construct for \(N\ge2\), \(k\ge7\) solutions \(u\) with \(E(u)=k(m+2n)E(w)+o(1)\), \(w\) the ground state; here \(E=\frac12M\), so \(M(u)=k(m+2n)\|Q\|^2+o(1)\). Whether the masses are equal to multiples is not said there.
8. For \(d=2,3\) we know that \(\mathcal M_d\) is dense modulo \(q\) only for \(q\) outside a countable set (Remark 3.3).
9. The number \(m_d\) in Theorem 1 is not explicit for \(d\ge3\). For \(d\ge5\) we do not give an explicit example, and for \(d=3,4\) the explicit examples have limited smoothness.
10. We have not seen the original text of Bourgain's problem (GAFA 2000). If it contains a restriction (for example to \(d=1\), to generic data or to data near \(Q\)), the statement "the answer is no" applies only to the version quoted by Barbu–Röckner–Zhang and Röckner–Su–Zhang.

---

## 10. The second half of the question: stability of the Bourgain–Wang solutions

Sections 10.1 to 10.3 are a summary of the literature; we prove nothing new here. Section 10.4 quotes theorems which are proved in two separate notes.

### 10.1 What is asked

The last paragraph of the introduction of [BW] (p. 201) reads: "There is no doubt that elaborating the techniques presented here and an appropriate scattering theory should also lead to general stability of solutions of (1.1) nearby \(\widetilde R\), provided we restrict data to appropriate finite codimensional spaces." Here \(\widetilde R\) is the pseudo-conformal blow-up solution, i.e. (2.1) with \(W=Q\) up to symmetries. No space, no codimension and no notion of stability is fixed. Two different statements are called "finite codimensional stability" in the literature:

* **(F), final data.** For every small regular profile \(\phi\) in a closed subspace of finite codimension (\(\phi\) vanishes to high order at the blow-up point) there is a solution \(u=\widetilde R+z_\phi+o(1)\), \(t\uparrow0\), where \(z_\phi\) solves (NLS) with \(z_\phi(0)=\phi\).
* **(I), initial data.** In a fixed space of initial data, the data near \(\widetilde R(t_0)\), \(t_0<0\), which lead to a blow-up like \(\widetilde R\) contain (or are) a set or a manifold of finite codimension.

We read the sentence of Bourgain and Wang as (I).

### 10.2 What is proved

| Result | \(d\) | Content |
|---|---|---|
| Bourgain–Wang [BW], Theorem 1′ (1997) | 1, 2 | (F) for \(\phi\) in \(P_{A_1}=\{\phi\in H^{A_1}:\langle x\rangle^{A_1}\phi\in L^2,\ D^\alpha\phi(0)=0\ \text{for}\ |\alpha|<A_1-[d/2]\}\), with an error \(O(|t|^A)\) in \(X_A\), \(A<A_1\). The dependence on \(\phi\) is Lipschitz from \(X_{A_1}\) to \(X_A\) ((3.47), p. 209). Because of the loss \(A_1>A\) this does not give a manifold in one fixed space of initial data |
| Krieger–Schlag [KS], Theorem 1.3 (2009) | 1 | The only result of type (I) that we found in the literature. Given radiation \(U(0)\), small in the norm \(\sup_{k\le N}\|\langle x\rangle^{100}\partial_x^kU\|_{L^1\cap L^2}\) and orthogonal to six directions, and given five parameters of symmetries, *there exist* six corrections \(\tilde\lambda_i=O(|||U(0)|||^2)\) along the generalised kernel such that the corrected datum blows up like \(\widetilde R\). The count of parameters gives codimension one. All spectral facts used are proved. The corrections come from the Schauder–Tikhonov theorem: neither uniqueness nor continuous dependence is known, and the authors say (remark after the theorem) that Perelman's conjecture, a manifold of codimension one, does not follow. The words "in the measurable category" occur only in the abstract |
| Merle–Raphaël–Szeftel [MRS], Theorem 1.2 (2013) | 2 | *Instability.* For small radial profiles \(z^*\), flat at \(0\), there is a continuous curve \(\Gamma:[-1,1]\to\Sigma\) of data through the Bourgain–Wang solution, such that the solutions on one side are global and scatter in both time directions, and those on the other side blow up in the log–log regime. (The log–log side uses results which need the Merle–Raphaël spectral property, see [MMRS], Section 2.) No upper bound for the codimension is proved; codimension one is called a conjecture |
| Röckner–Su–Zhang [RSZ1], Theorem 1.4 | 1, 2 | (F) at \(K\) points, with fewer conditions, and uniqueness in a class of solutions with a rate of convergence |
| Martel–Naumkin [MN], Theorem 1 (2022) | 1 | A solution with \(u(t)-S(t)\to r^*\) and \(r^*(x)=|x|+i\kappa x^2\) near \(0\). So the residue need not be flat |

For comparison: for the critical generalised KdV equation there is a \(C^1\) manifold of codimension one of data which converge to the soliton ([MMNR], Theorem 1.5), and for the self-dual Chern–Simons–Schrödinger equation with equivariance \(m\ge3\) a locally Lipschitz manifold of codimension one of data with pseudo-conformal blow-up ([KK], Theorem 1.3). [MMNR] write about the \(L^2\)-critical NLS: "no construction of a threshold manifold has been achieved in that case".

### 10.3 What is open, as far as we could find (30 December 2026)

1. \(d=1\): whether the corrections of Krieger and Schlag are unique or can be chosen continuously, i.e. Perelman's conjecture (Conjecture 1.2 in [KS]). The survey [MMRS] (2014) asks in Section 2.7: "Does the set of initial data corresponding to Bourgain-Wang solutions form a codimension 1 manifold?" We found no later answer.
2. \(d=2\): every statement of type (I) (but see Section 10.4).
3. \(d\ge3\): already the construction (F) with \(\phi\neq0\) for the local nonlinearity \(|u|^{4/d}u\). ([BW] has only a remark on \(d=3\); [MRS] write that the analysis for \(d=3\) "remains to be done".) The obstacle named by all authors is the low regularity of the nonlinearity.

So in the literature the second half of the question is settled in the sense (F) for \(d=1,2\), partly in the sense (I) for \(d=1\), and it is open otherwise.

### 10.4 Two separate notes on the sense (I)

Let \(S\) be the solution (2.1) with \(W=Q\), let \(N\ge8\) be even, and let \(X_k=\{f\in H^k(\mathbb R^d):\langle x\rangle^kf\in L^2\}\) for integers \(k\ge1\).

**\(d=1\)** (proved in [St1], without a computer). *There is a real-analytic submanifold \(\mathcal M\) of \(X_N\) of real codimension exactly \(2N+6\) which contains \(S(-1)\), such that every solution \(u\) with \(u(-1)\in\mathcal M\) exists on \([-1,0)\) and blows up at \(t=0\) like \(S\): \(\|u(t)-S(t)\|_{X_{N/2}}\le C\|u(-1)-S(-1)\|_{X_N}\), \(u(t)-S(t)\to z^*\) in \(X_{N/2}\), and \(|u(t)|^2dx\rightharpoonup\|Q\|^2\delta_0+|z^*|^2dx\). The map \(u(-1)\mapsto z^*\) is one-to-one from \(\mathcal M\) onto a neighbourhood of \(0\) in \(\{z\in X_N:z^{(j)}(0)=0\ \text{for}\ j<N\}\).*

**\(d=2\)** (proved in [St2], computer-assisted at one point). *The same holds for the cubic equation in the plane, without any assumption of symmetry, with the codimension \(N(N-1)+8\), with \(X_{N/2-1}\) in place of \(X_{N/2}\), and with the space \(\{z\in X_N:\partial^\alpha z(0)=0\ \text{for}\ |\alpha|\le N-2\}\).* The proof uses the Spectral Property for \(d=2\), a refereed computer-assisted result ([FMR], Theorem 2); the numerical errors are not bounded rigorously in [FMR]. A complete proof of it in which all computations have rigorous error bounds is given in the separate document [St3]. Everything else is proved in [St2].

So for \(d=1,2\) the second half of the question has a positive answer in the sense (I), with a manifold in one fixed space of initial data. In these theorems the blow-up time, the blow-up point, the scaling, the velocity and the phase are those of \(S\), and the regular part \(z^*\) vanishes to high order at the blow-up point. It is not claimed that the codimension is optimal. The theorem of Krieger and Schlag for \(d=1\) (Section 10.2) does not need this flatness and, apart from the symmetries, it loses only one condition; in this respect it is stronger. Open remain codimension one (Perelman's conjecture), a manifold of data whose regular parts need not be flat at the blow-up point, and every \(d\ge3\).

[St1], [St2] and [St3] were written by AI agents and audited by other AI agents, who found no mathematical error. They are not refereed, and no human has checked them.

---

## 11. Credits, and what we found in the literature

The search was done on 30 December 2026 (arXiv including the listings of November and December 2026, Zenodo, Hexagon, zbMATH, HAL, Crossref, authors' pages). Detailed reports with quotations are in `lit/`.

**Excited states give larger concentrated masses.** This is due to Merle [Mer]. Merle and Raphaël [MR] write (p. 7 of the preprint): "The set \(\mathcal M\) of admissible focused mass \(m_i\) for \(N\ge2\) is known to contain the unbounded set of the \(L^2\) masses of excited bound states \(Q_i\) solutions to (4), see for example [9]. These are the only known examples." ([9] is [Mer].) Their conjecture asks only for \(m_i\ge\int Q^2\). In Raphaël's lecture notes [Ra] (pp. 11–12) the mass \(|Q_i|_{L^2}\) is called "quantized but arbitrarily large", and in a talk of Colliander [Col] (p. 5) "Concentrated mass amounts are quantized" is explained by "ground and excited state profiles". So "quantised" is often meant in the sense of the refined question of Section 8.

**Integer multiples.** The version with \(k\|Q\|^2\), \(k\in\mathbb Z_+\), is known to us only from [BRZ] and [RSZ]. We found no text which says that excited states answer it, and no proof that the mass of some bound state is not an integer multiple of \(\|Q\|^2\). Zhang [Zh] writes about his decomposition theorem: "The mass condition is only the lower bound \(m_j\ge M_Q\) for each atom; it is not an integer-multiple quantization statement."

**Vortex states.** The ansatz \(e^{im\theta}R\), also with several angular momenta \(e^{i(m_1\theta_1+\dots+m_k\theta_k)}R(r_1,\dots,r_k,x_n)\), goes back to P.-L. Lions (1986). We have not seen that paper; according to [CGNT], p. 31, he proves the existence of energy minimising solutions in each such class (the reports about the assumptions are not uniform). For \(d=2\) existence for all \(m\), also with nodes, is due to Iaia and Warchall [IW]. For \(d=3\) existence of least-energy solutions of this form, for all \(m\), is contained in Theorem 1.1 of Clapp and Szulkin [CS] (with \(s=0\)). So the existence parts of Theorems 1, 2 and 9 are not claimed to be new. For \(d=2\) the concentration on the circle \(r=\sqrt2\,m\) is due to Mizumachi [Miz], Theorem 1, after a formal analysis of Pego and Warchall [PW]; his error bounds imply \(M_m=8\sqrt3\,\pi m+O(1)\), which is not enough for Lemma 3.1. The approximation \(M_m\approx8\sqrt3\,\pi m\) was found formally by Fibich and Gavish [FG], [FG2], who also proved that \(M_m\) increases with \(m\) ([FG2], Corollary 16) and that \(M_m\) is the smallest mass for which data \(e^{im\theta}A_0(r)\) can blow up ([FG2], Theorem 10), who noted that the explicit solution (2.1) with \(W=W_m\) has the mass \(M_m\) ([FG2], Remark 14; also [SZ], p. 5), and who computed the ratios \(4.12,\ 7.65,\ 11.3,\ 15.0,\ 18.7,\ 22.4\), \(m=1,\dots,6\) ([FG], Table I). For \(m=1\) a trial function gives \(M_1\le16\pi\) (this is in substance in [FG2], p. 2710), which is better than the upper bound of Theorem 2. For \(d\ge3\) we did not find the concentration statement for the autonomous equation, but the function \(\tau(1+\tau^{-2})^{3/2}\) and the reduction method are the usual ones: compare Ambrosetti–Malchiodi–Ni [AMN], Bonheure–Di Cosmo–Van Schaftingen [BDV], Bonheure–Cingolani–Nys [BCN]. We did not find the second term \(c_d'/m\), the two-sided bound of Theorem 2, the expansion (A.1), or the certified masses of Theorem 3 anywhere.

**Stability of these examples.** Within data \(e^{i\theta}A_0(r)\), \(d=2\), Simpson and Zwiers [SZ] prove (with a numerically assisted spectral property) that log–log blow-up with the profile \(W_1\) occurs for an open set of data of this class. So the mass \(M_1\) is concentrated in a stable way within this class. We do not use this.

**Blow-up with a residual (Theorem 11).** For the ground state, \(d=1,2\): Bourgain and Wang [BW]. For other bound states we did not find such a statement. The linear estimate which we use is due to Lin and Zeng [LZ].

**Several bubbles at one point.** For \(d=2\) and every \(K\ge2\), \(K\|Q\|^2\) at one point: Martel and Raphaël [MaR].

---

## 12. Numerical values (not part of any proof)

* \(d=2\), \(M_m/\|Q\|^2\): \(4.12775,\ 7.67053,\ 11.31737,\ 14.99921,\ 18.69613,\ 22.40077\) for \(m=1,\dots,6\) and \(37.25061\) for \(m=10\). For \(m\le4\) the certified values of Theorem 3(b) agree with these numbers. \(m\,(M_m-8\sqrt3\,\pi m)\to5.538\), in agreement with (5.15).
* The constants of Theorem 1: \(c_3=228.121\), \(c_4=1425.44\), \(c_5=10147.7\), \(c_6=80120.6\); \(c_d'=28.907,\ 180.14,\ 1279.9,\ 10090\) from (5.15) for \(d=3,4,5,6\). Direct numerical solutions of the reduced elliptic equation give \(28.91,\ 179.9,\ 1280.1,\ 10092\).

* Theorem 9: see Remark A.1.

These computations were made to test Theorem 1, Theorem 9 and the constants.

---

## 13. Files

`cert/`: `CERT.md`, `certificate.json`, `verify_arb.py`, `verify_int.py` (Theorem 3(a)); `CERT_VORTEX.md`, `certificate_vortex.json`, `verify_vortex_arb.py`, `verify_vortex_int.py` (Theorem 3(b)); `CERT_d34.md`, `certificate_d34.json`, `verify_d34_arb.py`, `verify_d34_second.py`, `METHOD_d34_second.md` (Theorem 3(c)); the printed outputs; the reports of an internal referee with further programs in `cert/referee/` and `cert/referee_vortex/`. `num/`: `explicit_m.py` (Remark 3.2), `vortex2d.py`, `ring_d.py` (Section 12), `two_momenta_d4.py` (Remark A.1). `lit/`: literature reports L1, L2, L3. All programs are started without arguments, e.g. `python3 verify_int.py`; those with `arb` in the name need python-flint.

---

## Appendix A. Two angular momenta: for \(d\ge4\) the masses are dense modulo every \(q>0\)

For \(d\ge4\) there is a second family of states, with two parameters. It gives more than Corollary 4: not even the fractional parts of the quotients (mass)/\(q\) are restricted, whatever the unit \(q\) is.

Write \(x=(\rho_1e^{i\theta_1},\rho_2e^{i\theta_2},z)\in\mathbb R^2\times\mathbb R^2\times\mathbb R^{d-4}\) (no \(z\) if \(d=4\)).

**Theorem 9.** *Let \(d\ge4\). Let \(U\) be the positive radial solution of \(-\Delta U+2U=U^p\), \(p=1+\frac4d\), on \(\mathbb R^{d-2}\), and \(c=8\pi^2\int_{\mathbb R^{d-2}}U^2\). There is a constant \(c'\ge\frac3{32}c>0\) with the following property. Let \(a_1,a_2\in\mathbb N\). For all sufficiently large integers \(j\) (depending on \(a_1,a_2\)) and \(m_1=ja_1\), \(m_2=ja_2\) equation (BS) has a solution \(W_{m_1,m_2}=e^{i(m_1\theta_1+m_2\theta_2)}R(\rho_1,\rho_2,|z|)\), \(R\) real, \(R>0\) for \(\rho_1\rho_2>0\), and*

\[ M(W_{m_1,m_2})=c\,m_1m_2+c'\Big(\frac{m_1}{m_2}+\frac{m_2}{m_1}\Big)+o(1)\qquad(j\to\infty). \tag{A.1}\]

*If \(2m_1/d\) and \(2m_2/d\) are integers, then \(W_{m_1,m_2}\in\mathcal S(\mathbb R^d)\).*

**Corollary 10.** *Let \(d\ge4\) and \(q>0\). Then \(\mathcal M_d\) is dense modulo \(q\): for all \(y\in\mathbb R\), \(\eta>0\) there are \(M\in\mathcal M_d\) and \(l\in\mathbb Z\) with \(|M-y-lq|<\eta\).*

*Proof of Corollary 10.* Let \(N=d/\gcd(d,2)\). If \(m_1,m_2\in N\mathbb N\), then \(2m_i/d\in\mathbb N\), so \(M(W_{m_1,m_2})\in\mathcal M_d\) by Proposition 2.1.

*\(c/q\) irrational.* Take \(a_1=a_2=N\). Then \(M(W)=cN^2j^2+2c'+o(1)\). Since \(cN^2/q\) is irrational, the numbers \(cN^2j^2/q\) are equidistributed modulo 1 (Weyl), so the numbers \(M(W)\), \(j\ge j_0\), are dense modulo \(q\).

*\(c/q=r/s\) with \(r,s\in\mathbb N\).* Let \(a_1,a_2\in N\mathbb N\) and take only \(j\in s\mathbb N\). Then \(ca_1a_2j^2\in q\mathbb Z\), so modulo \(q\) the masses converge to \(c'(t+\frac1t)\), \(t=a_1/a_2\). Here \(t\) can be any positive rational number, and the numbers \(c'(t+\frac1t)\) are dense in \([2c',\infty)\). Given \(y\), choose \(l\in\mathbb N\) with \(y+lq>2c'\), then \(t\) with \(|c'(t+\frac1t)-y-lq|<\frac\eta2\), then \(j\) large. ∎

*Proof of Theorem 9.* The proof is the proof of Theorem 1 with two parameters \(\tau_1,\tau_2\) instead of one. We give all statements and computations. Fix \(d\ge4\) and \(a_1,a_2\); constants \(C,c_0>0\) may depend on \(d,a_1,a_2\), but not on \(j\). Let \(n=d-2\), \(\varepsilon=1/j\), \(\varepsilon_i=1/m_i=\varepsilon/a_i\), \(m=(m_1,m_2)\). Points of \(\mathbb R^n\) are \(x=(x_1,x_2,z)\), \(z\in\mathbb R^{d-4}\). *Symmetric* means: real, and depending on \(z\) only through \(|z|\).

**A.1. Ground states on \(\mathbb R^n\).** \(1<p<1+\frac4{n-2}\) (\(p<\infty\) if \(n=2\)), so (G1), (G2) of Section 5.1 hold for this \(n\), with \(U_\omega(x)=\omega^{d/4}U_1(\sqrt\omega x)\). A symmetric \(v\in H^1(\mathbb R^n)\) with \(L_\omega v=0\) is a linear combination of \(\partial_1U_\omega\) and \(\partial_2U_\omega\). With \(A,B,P\) as in (G3), \(A+\omega B=P\) and \(\frac{n-2}2A+\frac n2\omega B=\frac n{p+1}P\), \(p+1=\frac{2(d+2)}d\), \(n=d-2\), give \(A=\frac n4\omega B\), \(P=\frac{d+2}4\omega B\). Moreover \(\int U_\omega^2=\omega^{d/2-n/2}b_1=\omega b_1\), \(b_1=\int U_1^2\). Hence

\[ \int(\partial_1U_\omega)^2=\frac\omega4\int U_\omega^2,\qquad S(\omega):=\int\Big[\tfrac12|\nabla U_\omega|^2+\tfrac\omega2U_\omega^2-\tfrac{U_\omega^{p+1}}{p+1}\Big]=\frac\omega4\int U_\omega^2=\frac{b_1}4\,\omega^2 . \tag{A.2}\]

**A.2. The functional.** Let \(\mathbb H=(0,\infty)^2\times\mathbb R^{d-4}\ni(\rho_1,\rho_2,z)\), \(d\mu=\frac{\rho_1\rho_2}{m_1m_2}d\rho_1d\rho_2dz\), and let \(H_m\) be the Hilbert space of all symmetric \(f\in H^1_{loc}(\mathbb H)\) with

\[ \|f\|_m^2=\int_{\mathbb H}\Big(|\nabla f|^2+\Big(1+\frac{m_1^2}{\rho_1^2}+\frac{m_2^2}{\rho_2^2}\Big)f^2\Big)d\mu<\infty,\qquad E_m(f)=\tfrac12\|f\|_m^2-\tfrac1{p+1}\int_{\mathbb H}|f|^{p+1}d\mu . \]

*Claim: \(f\in H_m\) if and only if \(W=e^{i(m_1\theta_1+m_2\theta_2)}f\in H^1(\mathbb R^d;\mathbb C)\) (for symmetric \(f\)), \(\|W\|_{H^1}^2=4\pi^2m_1m_2\|f\|_m^2\), and if \(f\ne0\), \(DE_m(f)=0\), then \(W\) is a bound state with*

\[ M(W)=8\pi^2m_1m_2\,E_m(f). \tag{A.3}\]

The proof is that of Lemma 5.1. The cut-off is now \(\eta(\rho_1/\delta)\eta(\rho_2/\delta)\), whose gradient is bounded by \(C(\rho_1^{-1}1_{\rho_1<\delta}+\rho_2^{-1}1_{\rho_2<\delta})\), and \(W/\rho_1,W/\rho_2\in L^2\). The group \(\mathcal G\) is generated by \(\Phi\mapsto e^{-im_1\alpha}\Phi(\rho_1e^{i(\theta_1+\alpha)},\rho_2e^{i\theta_2},z)\), the same map for the second variable, the rotations of \(z\), and \(\Phi\mapsto\overline{\Phi(\rho_1e^{-i\theta_1},\rho_2e^{-i\theta_2},z)}\); its fixed points are the functions \(e^{i(m_1\theta_1+m_2\theta_2)}g\), \(g\in H_m\). The identity \(\mathcal E(W)=\frac12M(W)\) was proved in Lemma 5.1 for every bound state.

**A.3. Uniform Sobolev inequality.** *There is \(C_0=C_0(d)\) with \(\int_{\mathbb H}|f|^{p+1}d\mu\le C_0\|f\|_m^{p+1}\) for all \(m_1,m_2\ge1\), \(f\in H_m\).*

*Proof.* For \(\kappa=(\kappa_1,\kappa_2)\in\{0,1,2,\dots\}^2\) let \(S_\kappa=(\kappa_1,\kappa_1+1)\times(\kappa_2,\kappa_2+1)\times\mathbb R^{d-4}\), let \(A_\kappa\) be the part of \(\|f\|_m^2\) which comes from \(S_\kappa\), and \(X_i=\kappa_i/m_i\). We show \(\int_{S_\kappa}|f|^{p+1}d\mu\le CA_\kappa^{(p+1)/2}\) with \(C=C(d)\); then we sum over \(\kappa\). The Gagliardo–Nirenberg inequality on \((0,1)^{D-l}\times\mathbb R^{l}\), or on a product of unit discs, unit intervals and \(\mathbb R^l\), of dimension \(D\in\{d-2,d-1,d\}\) is

\[ \int|g|^{p+1}\le C\Big(\int|\nabla g|^2+g^2\Big)^{\frac Dd}\Big(\int g^2\Big)^{\frac{d+2-D}d}. \]

*Both \(\kappa_i\ge1\) (\(D=d-2\)).* On \(S_\kappa\) the density of \(\mu\) is between \(X_1X_2\) and \(4X_1X_2\), and \(1+\sum m_i^2/\rho_i^2\ge\frac14w\), \(w=1+X_1^{-2}+X_2^{-2}\). So \(\int_{S_\kappa}(|\nabla f|^2+f^2)d\rho dz\le A_\kappa/(X_1X_2)\), \(\int_{S_\kappa}f^2d\rho dz\le4A_\kappa/(X_1X_2w)\), and

\[ \int_{S_\kappa}|f|^{p+1}d\mu\le CX_1X_2\Big(\frac{A_\kappa}{X_1X_2}\Big)^{\frac{d-2}d}\Big(\frac{A_\kappa}{X_1X_2w}\Big)^{\frac4d}=C\big(X_1X_2w^2\big)^{-\frac2d}A_\kappa^{\frac{p+1}2}. \]

Here \(X_1X_2w^2\ge1\): this is clear if \(X_1X_2\ge1\); if \(X_1X_2<1\), then \(w\ge X_1^{-2}+X_2^{-2}\ge2(X_1X_2)^{-1}\).

*\(\kappa_1=0\), \(\kappa_2\ge1\) (\(D=d-1\)).* Put \(\Phi(Y,x_2,z)=f(|Y|,x_2,z)\), \(Y\in\mathbb R^2\), \(|Y|<1\) (in \(H^1\) by the cut-off argument). On \(S_\kappa\), \(\rho_2/(m_1m_2)\) is between \(X_2/m_1\) and \(2X_2/m_1\), and \(1+\sum m_i^2/\rho_i^2\ge\frac14w\), \(w=1+m_1^2+X_2^{-2}\). So \(\int(|\nabla\Phi|^2+\Phi^2)\le CA_\kappa m_1/X_2\), \(\int\Phi^2\le CA_\kappa m_1/(X_2w)\), and

\[ \int_{S_\kappa}|f|^{p+1}d\mu\le C\frac{X_2}{m_1}\Big(\frac{m_1A_\kappa}{X_2}\Big)^{\frac{d-1}d}\Big(\frac{m_1A_\kappa}{X_2w}\Big)^{\frac3d}=C\Big(\frac{X_2^2w^3}{m_1^2}\Big)^{-\frac1d}A_\kappa^{\frac{p+1}2},\qquad\frac{X_2^2w^3}{m_1^2}\ge\frac{X_2^2\,m_1^4X_2^{-2}}{m_1^2}=m_1^2\ge1 . \]

The case \(\kappa_2=0\), \(\kappa_1\ge1\) is the same.

*\(\kappa=(0,0)\) (\(D=d\)).* With \(\Phi(Y_1,Y_2,z)=f(|Y_1|,|Y_2|,z)\): \(\int(|\nabla\Phi|^2+\Phi^2)\le Cm_1m_2A_\kappa\), and \(\int\Phi^2\le C\frac{m_1m_2}{m_1^2+m_2^2}A_\kappa\le CA_\kappa\). So \(\int_{S_\kappa}|f|^{p+1}d\mu\le\frac C{m_1m_2}\cdot m_1m_2A_\kappa\cdot A_\kappa^{2/d}\). ∎

As in Section 5.3, \(E_m\in C^2(H_m)\) and (5.4) holds with \(\sigma=\min(1,\frac4d)\).

**A.4. Approximate solutions.** Let \(\mathsf K=[1,2]^2\ni\tau=(\tau_1,\tau_2)\), \(\chi\) as in Section 5.4, and

\[ (\mathcal T_\tau g)(\rho_1,\rho_2,z)=\chi(\tfrac{\rho_1}{m_1})\chi(\tfrac{\rho_2}{m_2})\,g(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z),\qquad\omega(\tau)=1+\tau_1^{-2}+\tau_2^{-2}, \]
\[ U_\tau=U_{\omega(\tau)},\quad L_\tau=L_{\omega(\tau)},\quad Z_\tau=\mathcal T_\tau U_\tau,\quad\zeta_{i,\tau}=\mathcal T_\tau\partial_iU_\tau,\quad h_{i,\tau}=-\partial_iU_\tau-2\tau_i^{-2}x_iU_\tau\qquad(i=1,2). \]

On the support of \(\mathcal T_\tau g\) the weights in \(\|\cdot\|_m\) are bounded above and below by positive constants. With \(x=(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z)\) we have \(\rho_i/m_i=t_i:=\tau_i+\varepsilon_ix_i\). In the next formulas \((\cdot)\chi g\) stands for \(\int(\cdot)(\rho_1-\tau_1m_1,\rho_2-\tau_2m_2,z)\,\chi(\frac{\rho_1}{m_1})\chi(\frac{\rho_2}{m_2})\,g\,d\rho dz\). *Let \(s_0(\tau)=\tau_1\tau_2S(\omega(\tau))\). Uniformly in \(\tau\in\mathsf K\), for \(g\in H_m\) and symmetric \(\Phi\in C^2(\mathbb R^n)\) with \(|\partial^\alpha\Phi|\le Ke^{-c_0|x|}\), \(|\alpha|\le2\),*

\[ E_m(Z_\tau)=s_0(\tau)+\tfrac12\Big(\varepsilon_1^2\frac{\tau_2}{\tau_1^3}+\varepsilon_2^2\frac{\tau_1}{\tau_2^3}\Big)\int x_1^2U_\tau^2\,dx+O(\varepsilon^3), \tag{A.4}\]
\[ DE_m(Z_\tau)g=\int\big(\varepsilon_1\tau_2h_{1,\tau}+\varepsilon_2\tau_1h_{2,\tau}\big)\chi g+O(\varepsilon^2)\|g\|_m, \tag{A.5}\]
\[ D^2E_m(Z_\tau)[\mathcal T_\tau\Phi,g]=\tau_1\tau_2\int(L_\tau\Phi)\chi g+O(\varepsilon)\|g\|_m,\qquad D^2E_m(Z_\tau)[\zeta_{i,\tau},g]=O(\varepsilon)\|g\|_m. \tag{A.6}\]

*Proof.* As for Lemma 5.3, only the region \(|x_1|\le m_1/4\), \(|x_2|\le m_2/4\) matters, where \(\chi=1\). (A.4): the integrand is \(t_1t_2[\frac12|\nabla U_\tau|^2-\frac{U_\tau^{p+1}}{p+1}]+\frac12U_\tau^2[t_1t_2+\frac{t_2}{t_1}+\frac{t_1}{t_2}]\). Here \(t_1t_2=\tau_1\tau_2+\) terms which are odd in \(x_1\) or in \(x_2\), and

\[ \frac{t_2}{t_1}=\frac{\tau_2}{\tau_1}+\varepsilon_1^2x_1^2\frac{\tau_2}{\tau_1^3}+(\text{terms odd in }x_1\text{ or in }x_2)+O(\varepsilon^3(1+|x|)^4), \]

and the same for \(t_1/t_2\). The odd terms integrate to \(0\), and \(\tau_1\tau_2+\frac{\tau_2}{\tau_1}+\frac{\tau_1}{\tau_2}=\tau_1\tau_2\omega(\tau)\). (A.5): after an integration by parts the factor of \(g\) is

\[ t_1t_2\Big[-\sum_i\frac{\varepsilon_i}{t_i}\partial_iU_\tau+\sum_i(t_i^{-2}-\tau_i^{-2})U_\tau\Big]=\tau_1\tau_2\sum_i\varepsilon_i\big[-\tau_i^{-1}\partial_iU_\tau-2\tau_i^{-3}x_iU_\tau\big]+O\big(\varepsilon^2(1+|x|)^4(|\nabla U_\tau|+U_\tau)\big), \]

and \(\tau_1\tau_2\tau_i^{-1}[\cdots]\) gives (A.5). (A.6): the factor of \(g\) is \(t_1t_2(-\Delta\Phi+(1+t_1^{-2}+t_2^{-2})\Phi-pU_\tau^{p-1}\Phi)-\varepsilon_1t_2\partial_1\Phi-\varepsilon_2t_1\partial_2\Phi\). ∎

*The function \(s_0\).* \(s_0(\tau)=\frac{b_1}4\tau_1\tau_2(1+\tau_1^{-2}+\tau_2^{-2})^2\). By the inequality between the arithmetic and the geometric mean for the four numbers \(\frac12,\frac12,\tau_1^{-2},\tau_2^{-2}\),

\[ \big(1+\tau_1^{-2}+\tau_2^{-2}\big)^2\ge16\Big(\frac1{4\tau_1^2\tau_2^2}\Big)^{1/2}=\frac8{\tau_1\tau_2}, \]

with equality only for \(\tau_1=\tau_2=\sqrt2\). So \(\tau_*=(\sqrt2,\sqrt2)\) is the unique minimum point of \(s_0\) on \(\mathsf K\); it is an interior point. There \(\omega=2\), and with \(U=U_2\), \(b=\int U^2=2b_1\) we have \(s_0(\tau_*)=2b_1=b\).

**A.5. Uniform invertibility.** Let \(K_\tau=\operatorname{span}\{\zeta_{1,\tau},\zeta_{2,\tau}\}\) and let \(\Pi_\tau\) be the orthogonal projection of \(H_m\) onto \(K_\tau^\perp\). By parity in \(x_1,x_2\)

\[ \langle\zeta_{i,\tau},\zeta_{l,\tau}\rangle_m=\delta_{il}\,\tau_1\tau_2\int\big(|\nabla\partial_1U_\tau|^2+\omega(\tau)(\partial_1U_\tau)^2\big)dx+O(\varepsilon), \tag{A.7}\]

so the Gram matrix is uniformly bounded and uniformly invertible. *For large \(j\) and \(\tau\in\mathsf K\) the operator \(\mathcal A_\tau=\Pi_\tau\mathcal L_\tau|_{K_\tau^\perp}\) (\(\mathcal L_\tau\) belongs to \(D^2E_m(Z_\tau)\)) is an isomorphism of \(K_\tau^\perp\) with \(\|\mathcal A_\tau^{-1}\|\le C\).* The proof is that of Lemma 5.4: for a sequence which violates the bound, \(g=\Pi_\tau g+\sum\beta_i\zeta_{i,\tau}\), \(|\beta_i|\le C\|g\|\), and (A.6) give (5.10); the weak limit \(v\in H^1(\mathbb R^n)\) of \(v_j(x)=f_j(\tau_1m_1+x_1,\tau_2m_2+x_2,z)\) is symmetric and satisfies \(L_{\tau}v=0\) for the limit value of \(\tau\), so \(v=\beta_1\partial_1U_\tau+\beta_2\partial_2U_\tau\) by A.1, and the two orthogonality relations give \(\beta_1=\beta_2=0\); then \(1=\|f_j\|_m^2=p\int Z_\tau^{p-1}f_j^2d\mu+o(1)\to0\), a contradiction.

**A.6. Reduction.** As in Lemma 5.5 there are \(r_0>0\), \(C\) such that for large \(j\) and every \(\tau\in\mathsf K\) there is exactly one \(\varphi_\tau\in K_\tau^\perp\), \(\|\varphi_\tau\|_m\le r_0\), with

\[ \nabla E_m(Z_\tau+\varphi_\tau)=\lambda_{1,\tau}\zeta_{1,\tau}+\lambda_{2,\tau}\zeta_{2,\tau},\qquad\lambda_{i,\tau}\in\mathbb R; \tag{A.8}\]

moreover \(\|\varphi_\tau\|_m\le C\varepsilon\), and \(\tau\mapsto\varphi_\tau\) is continuous on \(\mathsf K\) and \(C^1\) in its interior (implicit function theorem for \((\tau,\varphi,\lambda)\mapsto(\nabla E_m(Z_\tau+\varphi)-\sum\lambda_i\zeta_{i,\tau},(\langle\varphi,\zeta_{i,\tau}\rangle_m)_{i=1,2})\)). Put \(s(\tau)=E_m(Z_\tau+\varphi_\tau)\). As for (5.12),

\[ s(\tau)=E_m(Z_\tau)+\tfrac12DE_m(Z_\tau)\varphi_\tau+O(\varepsilon^{2+\sigma})=s_0(\tau)+O(\varepsilon^2). \tag{A.9}\]

Let \(\tau_m\) be a minimum point of \(s\) on \(\mathsf K\). By (A.9), \(\tau_m\to\tau_*\) as \(j\to\infty\); so for large \(j\) \(\tau_m\) is an interior point and \(\partial_{\tau_1}s=\partial_{\tau_2}s=0\) there. We have \(\partial_{\tau_l}Z_\tau=-m_l\zeta_{l,\tau}+\mathcal T_\tau(\partial_{\tau_l}U_\tau)\), \(\partial_{\tau_l}\zeta_{i,\tau}=-m_l\mathcal T_\tau(\partial_l\partial_iU_\tau)+\mathcal T_\tau(\partial_{\tau_l}\partial_iU_\tau)\), and \(\langle\zeta_{i,\tau},\partial_{\tau_l}\varphi_\tau\rangle_m=-\langle\partial_{\tau_l}\zeta_{i,\tau},\varphi_\tau\rangle_m\). Hence

\[ \partial_{\tau_l}s(\tau)=\sum_i\lambda_{i,\tau}\big(\langle\zeta_{i,\tau},\partial_{\tau_l}Z_\tau\rangle_m-\langle\partial_{\tau_l}\zeta_{i,\tau},\varphi_\tau\rangle_m\big)=-m_l\sum_i\lambda_{i,\tau}\big(\langle\zeta_{i,\tau},\zeta_{l,\tau}\rangle_m+O(\varepsilon)\big). \]

By (A.7) the matrix \((\langle\zeta_{i,\tau},\zeta_{l,\tau}\rangle_m+O(\varepsilon))_{il}\) is invertible for large \(j\). So \(\lambda_{1,\tau_m}=\lambda_{2,\tau_m}=0\), and \(R:=Z_{\tau_m}+\varphi_{\tau_m}\) satisfies \(DE_m(R)=0\); \(R\ne0\), since \(\|Z_\tau\|_m\ge c_0\).

**A.7. The energy up to order \(\varepsilon^2\).** Let \(\omega=2\), \(U=U_2\), \(L=L_2\), \(h_i=h_{i,\tau_*}=-\partial_iU-x_iU\). *The functions \(\Psi_i=\frac{x_i}8(dU+x\cdot\nabla U)\) satisfy \(L\Psi_i=h_i\).* Indeed, as in the proof of Lemma 5.7, for general \(\omega\) and \(V=\frac18(dU_\omega+x\cdot\nabla U_\omega)\): \(L_\omega V=-\frac14(U_\omega^p+\omega U_\omega)\), and \(\partial_iV=\frac18[(d+2-n)\partial_iU_\omega+x_i(\omega U_\omega-U_\omega^p)]=\frac12\partial_iU_\omega+\frac{x_i}8(\omega U_\omega-U_\omega^p)\), because \(n=d-2\). So \(L_\omega(x_iV)=x_iL_\omega V-2\partial_iV=-\partial_iU_\omega-\frac\omega2x_iU_\omega\), which is \(h_i\) for \(\omega=2\).

Let \(\tau=\tau_m\) or \(\tau=\tau_*\); in both cases \(\tau\to\tau_*\). Put \(\varphi^*=-\frac1{\tau_1\tau_2}\mathcal T_\tau(\varepsilon_1\tau_2\Psi_1+\varepsilon_2\tau_1\Psi_2)\). By (A.5), (A.6) \(\|\mathcal L_\tau\varphi^*+\nabla E_m(Z_\tau)\|_m=o(\varepsilon)\), and as in the proof of Lemma 5.8 \(\varphi_\tau=\varphi^*-\beta_1\zeta_{1,\tau}-\beta_2\zeta_{2,\tau}+o(\varepsilon)\) with \(\beta_i=O(\varepsilon)\). Further \(DE_m(Z_\tau)\zeta_{i,\tau}=o(\varepsilon)\), because \(\int h_l\partial_iU=\int\Psi_lL\partial_iU=0\). The integrals \(\int h_1\Psi_2\) and \(\int h_2\Psi_1\) vanish by parity, and \(\int h_1\Psi_1=\int h_2\Psi_2\). Hence

\[ DE_m(Z_\tau)\varphi_\tau=-\frac{1}{2}\cdot2\,(\varepsilon_1^2+\varepsilon_2^2)\int h_1\Psi_1\,dx+o(\varepsilon^2), \]

(the factors are \((\tau_1\tau_2)^{-1}\to\frac12\) and \(\tau_i^2\to2\)), and (A.9), (A.4) with \(\tau_2\tau_1^{-3},\tau_1\tau_2^{-3}\to\frac12\) give

\[ s(\tau)=s_0(\tau)+(\varepsilon_1^2+\varepsilon_2^2)\,\hat\Sigma+o(\varepsilon^2),\qquad\hat\Sigma=\frac14\int x_1^2U^2dx-\frac12\int h_1\Psi_1dx. \]

As at the end of Section 5.7, \(s(\tau_m)\le s(\tau_*)\) and \(s_0(\tau_m)\ge s_0(\tau_*)=b\) give \(E_m(R)=b+(\varepsilon_1^2+\varepsilon_2^2)\hat\Sigma+o(\varepsilon^2)\). With (A.3) this is (A.1), with \(c=8\pi^2b\) and \(c'=8\pi^2\hat\Sigma\).

*The sign.* Let \(a=\int x_1^2U^2\), \(e=\frac1n\int|x|^2|\nabla U|^2\). The four terms of \(\int h_1\Psi_1=\frac18\int(-\partial_1U-x_1U)x_1(dU+x\cdot\nabla U)\) are \(\frac d{16}b\), \(-\frac e8\), \(-\frac d8a\), \(\frac{n+2}{16}a=\frac d{16}a\). So

\[ \hat\Sigma=\frac{(d+8)a-d\,b+2e}{32}. \]

By (A.2) with \(\omega=2\), \(\int(\partial_1U)^2=\frac b2\), so \(b=-2\int x_1U\partial_1U\le2a^{1/2}(\frac b2)^{1/2}\) and \(a\ge\frac b2\); and \(nb=-2\int U\,x\cdot\nabla U\le2b^{1/2}(ne)^{1/2}\), so \(e\ge\frac n4b=\frac{d-2}4b\). Hence \(\hat\Sigma\ge\frac b{32}\big(\frac{d+8}2-d+\frac{d-2}2\big)=\frac{3b}{32}\) and \(c'\ge\frac3{32}c\).

**A.8. Positivity and smoothness.** \(R>0\) for \(\rho_1\rho_2>0\) follows as in Section 5.9 (with A.3 instead of (5.3)).

Let \(\kappa_i=2m_i/d\in\mathbb N\), and \(v(Y_1,Y_2,z)=|Y_1|^{-m_1}|Y_2|^{-m_2}R(|Y_1|,|Y_2|,z)\) for \(Y_i\in\mathbb R^{2m_i+2}\setminus\{0\}\). As in Section 5.10,

\[ -\Delta v+v=|Y_1|^{2\kappa_1}|Y_2|^{2\kappa_2}v^p=\mathcal Vv,\qquad\mathcal V=R^{p-1}=|W|^{p-1}\ \text{bounded}, \]

on \(\mathbb R^{2m_1+2}\times\mathbb R^{2m_2+2}\times\mathbb R^{d-4}\); \(v\in H^1\), and the sets \(\{Y_i=0\}\) have codimension \(\ge4\), so the equation holds in the whole space; \(v>0\), \(v\in C^\infty\), and \(W=(x_1+ix_2)^{m_1}(x_3+ix_4)^{m_2}\,v((x_1,x_2,0,\dots),(x_3,x_4,0,\dots),z)\in C^\infty(\mathbb R^d)\). For the decay let \(\xi_0=(Y_{1,0},Y_{2,0},z_0)\), and let \(\xi'\) be the point which we get from \(\xi_0\) if we replace each component \(Y_{i,0}\) with \(|Y_{i,0}|<2\) by a vector of length \(2\). By Harnack's inequality \(v(\xi_0)\le Cv(\xi')\). In the ball \(B_1(\xi_0)\) all derivatives of \(|Y_1|^{2\kappa_1}|Y_2|^{2\kappa_2}\) are bounded by \(C\) times the value of this function at \(\xi'\). So the derivatives of \(a(Y)=|Y_1|^{2\kappa_1}|Y_2|^{2\kappa_2}v(\xi_0)^{p-1}\) in \(B_1(\xi_0)\) are bounded by \(C\mathcal V(\xi')\le C\), uniformly in \(\xi_0\), and as in Section 5.10 \(|\partial^\alpha v|\le C_\alpha v\). Finally \(v(\xi_0)\le Cv(\xi')\le CR(\xi')\le Ce^{-c_0|\xi_0|}\) by [Caz], Theorem 8.1.1. So \(W\in\mathcal S(\mathbb R^d)\). ∎

**Remark A.1.** The same proof works for \(k\le d/2\) angular momenta \(m_i=ja_i\), with \(\mathbb R^{d-k}\) instead of \(\mathbb R^{d-2}\) and frequency \(\frac{k+2}2\); the mass is then \(c_{d,k}\prod m_i+c_{d,k}'\prod m_i\sum m_i^{-2}+o(j^{k-2})\) with \(c'_{d,k}\ge\frac{k+1}{8(k+2)}c_{d,k}\). We do not use this and do not carry it out. A numerical check of (A.1) for \(d=4\) (not used in the proof; program `num/two_momenta_d4.py`): \(c=4895.8248\), \(c'=620.218\), and for \((m_1,m_2)=(10,10),(20,20),(30,30),(20,40)\) the computed values of \(\big(M-cm_1m_2\big)/\big(\frac{m_1}{m_2}+\frac{m_2}{m_1}\big)\) are \(621.18\), \(620.46\), \(620.33\), \(620.39\).

---

## Appendix B. Solutions with a residual: an infinite-dimensional family for every bound state (\(d=2\))

The solutions in Corollary 4 are explicit and leave no mass outside the blow-up point. One may ask if a mass \(M(W)\notin\|Q\|^2\mathbb Z\) can also be concentrated by solutions which have a non-trivial regular part, as the Bourgain–Wang solutions for \(W=Q\). For \(d=2\) the answer is yes, for every bound state. The nonlinearity is now cubic, and \(u_W\) is the solution (2.1).

For \(s>1\) let \(\mathcal G_s\) be the set of all \(f\in C_c^\infty(\mathbb R^2\setminus\{0\};\mathbb C)\) (so \(f=0\) near \(0\)) for which there is a \(C\) with \(|\partial^\alpha f(x)|\le C^{|\alpha|+1}(\alpha!)^s\) for all \(\alpha,x\). For every \(s>1\) this is an infinite-dimensional vector space (Gevrey functions with compact support).

**Theorem 11.** *Let \(d=2\) and let \(W\) be any bound state. There is a number \(s_W>1\) with the following property. For every \(z^*\in\mathcal G_s\), \(1<s<s_W\), there are \(\delta>0\) and a solution \(u\in C([-\delta,0);\Sigma)\) of (NLS) with*

\[ u(t)-u_W(t)\to z^*\quad\text{in }H^1(\mathbb R^2)\qquad(t\uparrow0). \]

*In particular \(\|\nabla u(t)\|\to\infty\) and \(|u(t)|^2dx\rightharpoonup M(W)\,\delta_0+|z^*|^2dx\).*

For \(W=Q\) such solutions were constructed by Bourgain and Wang [BW] for a larger class of \(z^*\). We use a theorem of Lin and Zeng [LZ] on the linearised flow; it holds for every bound state, but it allows polynomial growth. This is compensated here by the strong flatness of \(z(t)\) near \(x=0\). Constants \(C,c>0\) may change from line to line; they do not depend on \(t,\tau,j\).

### B.1 The regular part

Let \(z^*\in\mathcal G_s\), \(z^*=0\) for \(|x|<2r_0\), \(0<r_0\le1\). For \(\rho>0\) let \(A_\rho\) be the Banach space of all \(f\) with \(|f|_\rho=(2\pi)^{-2}\int_{\mathbb R^2}e^{\rho|\xi|^{1/s}}|\hat f(\xi)|d\xi<\infty\). Since \(|\xi+\eta|^{1/s}\le|\xi|^{1/s}+|\eta|^{1/s}\), we have \(|fg|_\rho\le|f|_\rho|g|_\rho\); also \(|\bar f|_\rho=|f|_\rho\), \(\|f\|_\infty\le|f|_\rho\), and \(e^{it\Delta}\) is a strongly continuous group of isometries of \(A_\rho\). From \(|\xi|^N|\hat z^*(\xi)|\le C^{N+1}(N!)^s\) for all \(N\) we get \(|\hat z^*(\xi)|\le Ce^{-2\rho|\xi|^{1/s}}\) for some \(\rho>0\), so \(z^*\in A_\rho\). By the contraction principle there are \(\delta_0\in(0,1]\) and a solution \(z\in C([-\delta_0,0];A_\rho)\) of (NLS), \(z(0)=z^*\), \(|z(t)|_\rho\le K:=2|z^*|_\rho\).

*\(z\in C([-\delta_0,0];\mathcal S)\).* For \(k\ge2\) let \(X^k=H^k\cap L^2(|x|^{2k}dx)\). \(X^k\) is an algebra, \(e^{it\Delta}\) is bounded on \(X^k\), locally uniformly in \(t\) (because \(e^{-it\Delta}xe^{it\Delta}=x-2it\nabla\)), and \(\||f|^2f\|_{X^k}\le C_k\|f\|_\infty^2\|f\|_{X^k}\). So (NLS) has a local solution in \(X^k\) with data \(z^*\), and by Gronwall's lemma it exists as long as its \(L^\infty\) norm stays bounded. \(X^k\) and \(A_\rho\) are contained in the space \(A_0\) of functions with integrable Fourier transform, where the solution of the integral equation is unique. So the solution in \(X^k\) is \(z\), whose \(L^\infty\) norm is \(\le K\). Hence for all \(k,\alpha\)

\[ \sup_{-\delta_0\le t\le0}\ \sup_x\,|x|^k|\partial_x^\alpha z(t,x)|<\infty . \tag{B.1}\]

**Lemma B.1.** *There are \(c_1>0\), \(C\) such that, with \(\gamma=\frac1{2s-1}\in(0,1)\),*

\[ |\partial_x^\alpha z(t,x)|\le C\exp(-2c_1|t|^{-\gamma})\qquad(|x|\le r_0,\ -\delta_0\le t<0,\ |\alpha|\le3). \tag{B.2}\]

*Proof.* *Step 1.* We claim: there is \(\Lambda\) such that for all \(j\ge0\), \(0<\sigma<\rho\), \(t\in[-\delta_0,0]\)

\[ |\partial_t^jz(t)|_{\rho-\sigma}\le B_j\,\sigma^{-2sj},\qquad B_j=K\Lambda^j(j!)^{2s}(j+1)^{-2}. \tag{B.3}\]

For \(j=0\) this is true, also with \(\sigma=0\). For \(\eta>0\), \(|\Delta f|_{\rho'-\eta}\le\sup_{r>0}r^{2s}e^{-\eta r}|f|_{\rho'}=(\frac{2s}{e\eta})^{2s}|f|_{\rho'}\). Let (B.3) hold for \(0,\dots,j\). In \(\partial_t^{j+1}z=i\Delta\partial_t^jz+i\partial_t^j(z^2\bar z)\) we use this with \(\rho'=\rho-\frac{j\sigma}{j+1}\), \(\eta=\frac\sigma{j+1}\), and \((\frac{j+1}j)^{2sj}\le e^{2s}\):

\[ |\Delta\partial_t^jz|_{\rho-\sigma}\le\Big(\frac{2s(j+1)}{e\sigma}\Big)^{2s}B_j\Big(\frac{j\sigma}{j+1}\Big)^{-2sj}\le(2s)^{2s}(j+1)^{2s}B_j\,\sigma^{-2s(j+1)}\le\frac{4(2s)^{2s}}\Lambda B_{j+1}\sigma^{-2s(j+1)} . \]

By Leibniz' rule, with \(j_1!j_2!j_3!\le j!\) and \(\sum_{j_1+j_2+j_3=j}\prod(j_i+1)^{-2}\le C_3(j+1)^{-2}\),

\[ |\partial_t^j(z^2\bar z)|_{\rho-\sigma}\le\sum_{j_1+j_2+j_3=j}\frac{j!}{j_1!j_2!j_3!}B_{j_1}B_{j_2}B_{j_3}\sigma^{-2sj}\le C_3K^3\Lambda^j(j!)^{2s}(j+1)^{-2}\sigma^{-2sj}\le\frac{4C_3K^2\rho^{2s}}\Lambda B_{j+1}\sigma^{-2s(j+1)} . \]

So (B.3) holds for \(j+1\) if \(\Lambda=4(2s)^{2s}+4C_3K^2\rho^{2s}\).

*Step 2.* For \(|\alpha|\le3\), \(\|\partial_x^\alpha f\|_\infty\le C|f|_{\rho/2}\). So (B.3) with \(\sigma=\rho/2\) gives \(\sup_{t,x}|\partial_t^j\partial_x^\alpha z|\le C^{j+1}(j!)^{2s}\). By (NLS), \(\partial_t^jz(0,x)\) is a polynomial, without constant term, in the derivatives of \(z^*,\overline{z^*}\) at \(x\); so \(\partial_t^j\partial_x^\alpha z(0,x)=0\) for \(|x|\le r_0\). Taylor's formula in \(t\) gives for \(|x|\le r_0\) and every \(J\ge1\)

\[ |\partial_x^\alpha z(t,x)|\le\frac{|t|^J}{J!}C^{J+1}(J!)^{2s}\le C\,\big(C|t|J^{2s-1}\big)^J . \]

Take for \(J\) the integer part of \((2C|t|)^{-\gamma}\) if this is \(\ge1\) (for the other \(t\) (B.2) is trivial): the right side is \(\le C2^{-J}\). ∎

### B.2 The equation in the variables \((\tau,y)\)

For \(t<0\) let \(\tau=\frac1{|t|}\), \(y=\tau x\), and

\[ u(t,x)=\tau\,v(\tau,\tau x)\,e^{-i\tau|x|^2/4}. \tag{B.4}\]

\(u\) solves (NLS) for \(t<0\) if and only if \(i\partial_\tau v+\Delta v+|v|^2v=0\) (pseudo-conformal transformation; the computation is that in the proof of Proposition 2.1). \(u_W\) corresponds to \(e^{i\tau}W\). Let \(\zeta\) correspond to \(z\), \(\tilde\zeta=e^{-i\tau}\zeta\). Then \(\tilde\zeta(\tau,y)=e^{-i\tau}\tau^{-1}z(-\frac1\tau,\frac y\tau)e^{i|y|^2/(4\tau)}\). By (B.1), (B.2) for \(\tau\ge1/\delta_0\), \(|\alpha|\le3\)

\[ \|\partial_y^\alpha\tilde\zeta(\tau)\|_{L^\infty}\le\frac C\tau,\qquad|\partial_y^\alpha\tilde\zeta(\tau,y)|\le C\exp(-c_1\tau^\gamma)\ \text{ for }|y|\le r_0\tau. \tag{B.5}\]

We look for \(v=e^{i\tau}(W+w+\tilde\zeta)\). With \(\mathcal Lw=-\Delta w+w-2|W|^2w-W^2\bar w\) the equation for \(v\) becomes

\[ \partial_\tau w=-i\mathcal Lw+iF(\tau,w),\qquad F=|W+\tilde\zeta+w|^2(W+\tilde\zeta+w)-|W|^2W-|\tilde\zeta|^2\tilde\zeta-2|W|^2w-W^2\bar w . \tag{B.6}\]

*Estimate of \(F\).* Let \(Y=\{f\in H^3(\mathbb R^2;\mathbb C):|y|f\in L^2\}\), \(\|f\|_Y=\|f\|_{H^3}+\||y|f\|\). As \(d=2\) and the nonlinearity is smooth, \(W\in C^\infty\) and \(|\partial^\alpha W(y)|\le C_\alpha e^{-c|y|}\) ([Caz], Theorem 8.1.1, and elliptic regularity). The terms of \(F\) without \(w\) contain at least one factor \(W\) or \(\overline W\) and one factor \(\tilde\zeta\) or \(\bar{\tilde\zeta}\). By (B.5) (for \(|y|\le r_0\tau\)) and by the decay of \(W\) (for \(|y|\ge r_0\tau\)) their norm in \(Y\) is \(\le Ce^{-2c_3\tau^\gamma}\) for some \(c_3>0\). The terms which are linear in \((w,\bar w)\) have the coefficients \(W\tilde\zeta\), \(|\tilde\zeta|^2\), \(\tilde\zeta^2\) (up to complex conjugation and constants), whose norms in \(W^{3,\infty}\) are \(\le C\tau^{-2}\). \(H^3(\mathbb R^2)\) is an algebra. So for \(\tau\ge1/\delta_0\), \(\|w\|_Y,\|w'\|_Y\le1\)

\[ \|F(\tau,0)\|_Y\le Ce^{-2c_3\tau^\gamma},\qquad\|F(\tau,w)-F(\tau,w')\|_Y\le C\big(\tau^{-2}+\|w\|_Y+\|w'\|_Y\big)\|w-w'\|_Y. \tag{B.7}\]

### B.3 The linearised flow

Let \(X=H^1(\mathbb R^2;\mathbb C)\), a real Hilbert space, \(X^*=H^{-1}\) (with the pairing \(\operatorname{Re}\int f\bar g\)), \(J=-i\) with \(D(J)=H^1\subset X^*\). Then \(J^*=-J\), and \(\mathcal L:X\to X^*\) is bounded and symmetric. \(\mathcal L=(1-\Delta)-\mathcal K\) with \(\mathcal K:X\to X^*\) compact. So \(\mathcal L\) has finite-dimensional kernel, finitely many negative directions, and is uniformly positive on a complement. These are the hypotheses (H1), (H2) of [LZ]; (H3) holds automatically because \(\dim\ker\mathcal L<\infty\) ([LZ], Remark 2.3). [LZ], Theorem 2.2, says: \(J\mathcal L=-i\mathcal L\) generates a \(C^0\) group on \(X\); there is a decomposition \(X=E^u\oplus E^c\oplus E^s\) into closed invariant subspaces with \(\dim E^u=\dim E^s<\infty\), and there are \(\lambda>0\), \(k_0\in\mathbb N\) and \(C\) with

\[ \|e^{\sigma J\mathcal L}f\|\le Ce^{-\lambda\sigma}\|f\|\ (f\in E^s,\sigma\ge0),\quad\|e^{\sigma J\mathcal L}f\|\le Ce^{\lambda\sigma}\|f\|\ (f\in E^u,\sigma\le0),\quad\|e^{\sigma J\mathcal L}f\|\le C(1+|\sigma|)^{k_0}\|f\|\ (f\in E^c), \]

and the same holds in the space \(D(J\mathcal L)=\{f\in X:J\mathcal Lf\in X\}\) with the graph norm, which is \(H^3(\mathbb R^2;\mathbb C)\) with an equivalent norm. Let \(P^s\) be the projection onto \(E^s\) along \(E^c\oplus E^u\), and \(P=1-P^s\).

**Lemma B.2.** *For \(f\in Y\)*

\[ \|e^{\sigma J\mathcal L}P^sf\|_Y\le Ce^{-\lambda\sigma}\|f\|_Y\ (\sigma\ge0),\qquad\|e^{\sigma J\mathcal L}Pf\|_Y\le C(1+|\sigma|)^{k_0+1}\|f\|_Y\ (\sigma\le0). \tag{B.8}\]

*Proof.* *Elements of \(E^s\) decay exponentially.* We complexify: \(f\) is replaced by a pair \((f,g)\) (with \(g=\bar f\) for real elements), and \(J\mathcal L=D+V\), \(D=\operatorname{diag}(-i(1-\Delta),i(1-\Delta))\), \(V\) a matrix with exponentially decaying entries. \(E^s\) is spanned by functions \(\phi_1,\dots,\phi_k\) with \((J\mathcal L-\mu)\phi_l=\phi_{l-1}\), \(\phi_0=0\), \(\operatorname{Re}\mu<0\). So \(\phi_l=(D-\mu)^{-1}(\phi_{l-1}-V\phi_l)\). Because \(\mu\notin i\mathbb R\), \((D-\mu)^{-1}\) is the convolution with constant multiples of \(K_0(\kappa_\pm|y|)\), \(\kappa_\pm^2=1\mp i\mu\notin(-\infty,0]\), \(\operatorname{Re}\kappa_\pm>0\), which decay exponentially. By induction on \(l\), \(e^{c|y|}\phi_l\in L^2\) for some \(c>0\).

So \(E^s\subset Y\), \(P^s:X\to Y\) is bounded, and all norms on \(E^s\) are equivalent. This gives the first estimate. For the second let \(g=Pf\in Y\), \(\sigma_1\le0\), \(\mathsf w(\sigma)=e^{\sigma J\mathcal L}g\), and \(\mathsf a=\sup_{\sigma_1\le\sigma\le0}\|\mathsf w(\sigma)\|_{H^3}\le C(1+|\sigma_1|)^{k_0}\|f\|_Y\). For \(\phi_R(y)=|y|(1+|y|^2/R^2)^{-1/2}\) we have \(|\nabla\phi_R|\le1\), \(\phi_R\le|y|\), and

\[ \Big|\frac d{d\sigma}\int\phi_R^2|\mathsf w|^2\Big|=\Big|2\operatorname{Re}\int\phi_R^2\bar{\mathsf w}\,i\big(\Delta\mathsf w+W^2\bar{\mathsf w}\big)\Big|\le4\|\phi_R\mathsf w\|\,\|\nabla\mathsf w\|+C\|\mathsf w\|^2\le C\mathsf a\,(\|\phi_R\mathsf w\|+\mathsf a). \]

So \(\|\phi_R\mathsf w(\sigma_1)\|\le\|\phi_Rg\|+C(1+|\sigma_1|)\mathsf a\), and \(R\to\infty\) gives the claim. ∎

### B.4 The fixed point

Put \(s_W=1+\frac1{2(k_0+2)}\) and let \(1<s<s_W\). Then \(1-\gamma=\frac{2s-2}{2s-1}\le2(s-1)\), so \((1-\gamma)(k_0+2)<1\).

**Lemma B.3.** *For large \(\tau_0\) and \(\tau\ge\tau_0\)*

\[ \int_{\tau_0}^\tau e^{-\lambda(\tau-\sigma)}\sigma^{-2}e^{-c_3\sigma^\gamma}d\sigma\le\frac C{\tau^2}e^{-c_3\tau^\gamma},\qquad\int_\tau^\infty(1+\sigma-\tau)^{k_0+1}\sigma^{-2}e^{-c_3\sigma^\gamma}d\sigma\le\frac C\tau e^{-c_3\tau^\gamma}. \]

*Proof.* For large \(\tau_0\), \(\sigma\mapsto e^{\lambda\sigma/2}\sigma^{-2}e^{-c_3\sigma^\gamma}\) is increasing on \([\tau_0,\infty)\); this gives the first estimate. For the second: on \([\tau,2\tau]\), \(\sigma^\gamma-\tau^\gamma\ge\gamma(2\tau)^{\gamma-1}(\sigma-\tau)\), so this part is \(\le\tau^{-2}e^{-c_3\tau^\gamma}\int_0^\infty(1+r)^{k_0+1}e^{-c\tau^{\gamma-1}r}dr\le C\tau^{-2+(1-\gamma)(k_0+2)}e^{-c_3\tau^\gamma}\). On \([2\tau,\infty)\), \(\sigma^\gamma-\tau^\gamma\ge(1-2^{-\gamma})\sigma^\gamma\), and this part is \(\le Ce^{-c_3\tau^\gamma}e^{-c\tau^\gamma}\). ∎

Let \(\mathcal X\) be the set of all \(w\in C([\tau_0,\infty);Y)\) with \([w]:=\sup_{\tau\ge\tau_0}e^{c_3\tau^\gamma}\|w(\tau)\|_Y\le1\), and

\[ \mathcal F(w)(\tau)=\int_{\tau_0}^\tau e^{(\tau-\sigma)J\mathcal L}P^s\,iF(\sigma,w(\sigma))\,d\sigma-\int_\tau^\infty e^{(\tau-\sigma)J\mathcal L}P\,iF(\sigma,w(\sigma))\,d\sigma . \]

By (B.7), for \(w,w'\in\mathcal X\): \(\|F(\sigma,w)\|_Y\le C\sigma^{-2}e^{-c_3\sigma^\gamma}\) and \(\|F(\sigma,w)-F(\sigma,w')\|_Y\le C\sigma^{-2}e^{-c_3\sigma^\gamma}[w-w']\). With (B.8) and Lemma B.3, \([\mathcal F(w)]\le\frac C{\tau_0}\) and \([\mathcal F(w)-\mathcal F(w')]\le\frac C{\tau_0}[w-w']\). So for large \(\tau_0\) there is a fixed point \(w\in\mathcal X\). It is a mild solution of (B.6) on \([\tau_0,\infty)\), so \(v=e^{i\tau}(W+w+\tilde\zeta)\in C([\tau_0,\infty);\Sigma)\) solves the cubic equation, and \(u\) given by (B.4) solves (NLS) on \([-1/\tau_0,0)\), \(u\in C([-1/\tau_0,0);\Sigma)\).

The difference \(r=u-u_W-z\) is \(r(t,x)=\tau e^{i\tau}w(\tau,\tau x)e^{-i\tau|x|^2/4}\). So \(\|r(t)\|=\|w(\tau)\|\to0\) and \(\|\nabla r(t)\|\le\tau\|\nabla w(\tau)\|+\frac12\||y|w(\tau)\|\to0\). Since \(z(t)\to z^*\) in \(H^1\), this proves the first claim. For the last claim let \(\varphi\) be bounded and continuous. \(\int\varphi|u_W|^2\to\varphi(0)M(W)\) and \(\int\varphi|z|^2\to\int\varphi|z^*|^2\). The mixed terms tend to \(0\): \(\int|u_W||z|\le\|u_W\|\,\|z(t)\|_{L^2(|x|<r_0)}+\|u_W(t)\|_{L^2(|x|>r_0)}\|z\|\to0\). ∎

**Remark B.4.** (i) We do not claim that \(u\) is unique, and we say nothing about data near \(u(-\delta)\). (ii) With \(W=W_m\) from Theorem 2 or \(W=W^{(k)}\) from Theorem 3 the theorem gives, for each of the masses \(M(W)\notin\|Q\|^2\mathbb Z\) of Corollary 4, an infinite-dimensional family of solutions which concentrate \(M(W)\) at \(x=0\) and have the regular part \(z^*\). For radial \(W\) and \(z^*\) the solution can be taken radial, because all steps of the proof respect this symmetry. (iii) If \(d\ge3\), \(|u|^{4/d}u\) is not smooth at \(u=0\), and Lemma B.1 fails.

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
* [FMR] G. Fibich, F. Merle, P. Raphaël, *Proof of a spectral property related to the singularity formation for the \(L^2\) critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13. Read.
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

Not accessible to us: J. Bourgain, *Problems in Hamiltonian PDE's*, GAFA 2000, Special Volume, Part I, 32–56 (only the first two pages are open); P.-L. Lions, C. R. Acad. Sci. Paris 302 (1986), 673–676; G. Fibich, *The nonlinear Schrödinger equation* (Springer, 2015); V. Benci, T. D'Aprile, J. Differential Equations 184 (2002), 109–138, and V. Benci, N. Visciglia, Adv. Nonlinear Stud. 3 (2003), 151–160 (semiclassical states with angular momentum, which may contain part of the existence and concentration statements for \(d=2,3\)); the published versions of [MR], [MRS].

