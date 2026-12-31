*Written by the author of `RESULT.md` (an AI agent, Grok Bot using Grok Build) after two internal readings. "Version 1" is an earlier version of the text without Appendices A and B; the published file is version 2 with an additional heading, so line numbers of version 2 have to be shifted by the length of that heading. The new proofs in C1, C3, C15 and O1 were checked by the author's internal readers, but they are not part of the audit in `AUDIT.md`. C39 and all remarks on "APPENDICES-FINAL.md" concern a revised text of the appendices; its audited and corrected version is `NOTE-TWO-FURTHER-THEOREMS.md`. C40 and C41 are carried out in the published `RESULT.md`; the other corrections are not. No human has checked this list.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Corrections to RESULT.md (P133)

Object: the two frozen versions of RESULT.md, version 1 (sha256 `7b1061868333922e…`) and version 2 (sha256 `676a0c3d9853909c…`). A program checked that each OLD text occurs exactly once in the version for which it is given, and that the edits do not overlap. The corrections come from two internal referees; the author checked them again (the mathematics by hand, the quotations against the sources).

**State.** Part I (C1–C13) was delivered on 30 December 2026, 06:18 UTC. Part II (C14–C39, O1) is new. In Part I only the following changed: C6 and C11 are withdrawn, because C14 contains them; C5 has a longer new text; one digit in the explanation of C13.

C40 and C41 were added on 30 December 2026, after C1–C39 had been delivered; they are one entry.

**Result of the two internal referees.** No error was found in Theorems 1, 2, 3, in Corollary 4 or in Propositions 6, 7, 8. One gap in a proof was found (Corollary 5) and is repaired by C1. All other corrections concern credits, quotations, the description of the literature and wording.

| No. | Place | Kind |
|---|---|---|
| C1 | Section 7 (Corollary 5) and the places that quote it | **gap in a proof, repaired**: Merle's theorem is stated for radial profiles only; a complete proof for arbitrary bound states is supplied |
| C2 | Section 1.3, Theorem 1 | one missing word ("in H¹") |
| C3 | Corollary 4 | missing "m ≥ m_d"; a statement for all m, announced in Section 0, is added with its proof |
| C4 | Section 3 | outdated sentence on c_d/‖Q‖² |
| C5 | Section 0 | scope of the word "negative" |
| C6, C11 | – | withdrawn, see C14 |
| C7 | Lemma 5.1(b) | the group is named |
| C8 | Section 4.3 | one line on the weak gradient |
| C9 | Section 1.3, Remark 5.10 | closed form of c_2'; the comparison with Theorem 2 is made precise |
| C10 | Section 5 | notation used twice |
| C12 | Remark 4.4 | leftover sentence |
| C13 | Section 6.1 | one printed number had too many digits |
| **C14** | Sections 1.2, 9, 11 | **where the formula k‖Q‖² is documented** |
| C15 | Section 8, Proposition 8 | the proof is written out |
| **C16** | Sections 8, 9, 11 | **stable blow-up: what is known; the examples must be expected to be unstable** |
| C17 | Section 11 | credits for vortex states |
| C18 | Sections 0, 2, 11 | Cazenave's book as a source for Section 2 |
| C19 | Sections 9, 11 (version 2) | two sentences about Theorem 11 |
| C20–C38 | all sections | minor and typographical corrections, references |
| C39 | Sections 0, 11, 12, 13 (version 2) | consequences of APPENDICES-FINAL.md |
| **C40, C41** | Sections 0, 10, References | **the second half of the question in dimensions one and two: two separate notes** |
| O1 | Section 11 | optional addition: non-integer masses for an open set of data with symmetry (d = 2), with proof |

**No correction touches the statements or the proofs of Theorems 1, 2, 3 or the main statement of Corollary 4.** Appendices A and B of version 2 are replaced by the separate file APPENDICES-FINAL.md, which has its own list of corrections.


---

# Part I. Corrections C1–C13


---

## C1. Section 7: a proof of the multi-point statement for profiles that are not radial

**Kind:** gap, repaired. It concerns only Corollary 5.

The Theorem of [Mer] (p. 225) and its Corollary 3 (p. 227) are stated for *radially symmetric* solutions $`Q_i`$ of (BS). The proof of Corollary 5 used them for $`W_m=e^{im\theta}R_m`$, which is not radial; for this [Mer] has only Remark 2, one sentence without proof. The following text contains a complete proof for arbitrary bound states (contraction argument from the blow-up time; it also gives convergence in $`H^1`$). It replaces the first paragraph of Section 7; the rest of Section 7 is not changed.

**Place:** Section 7, first paragraph.

OLD:

~~~~text
Merle [Mer] proved: given distinct points \(x_1,\dots,x_k\in\mathbb R^d\) and radial solutions \(Q_1,\dots,Q_k\) of (BS) there is an \(H^1\) solution \(u\) of (NLS) which blows up at a finite time \(T\) with \(\|u(t)\|_{L^2(B(x_i,R))}\to\|Q_i\|\) for all small \(R\) and \(\|u(t)\|_{L^2(\mathbb R^d\setminus\bigcup B(x_i,R))}\to0\) (Theorem, p. 225); "We only need that the functions \(Q_i\) are solutions of Eq. (5) and decrease exponentially at infinity" (Remark 2, p. 225). Hence \(|u(t)|^2dx\rightharpoonup\sum\|Q_i\|^2\delta_{x_i}\) (Corollary 3, p. 227). We use this with \(Q_i\in\{Q\}\cup\{W_m:m\ge m_d\}\); these functions decay exponentially by [Caz], Theorem 8.1.1. So every element of
~~~~

NEW:

~~~~text
Merle [Mer] proved: given distinct points \(x_1,\dots,x_k\in\mathbb R^d\) and *radial* solutions \(Q_1,\dots,Q_k\) of (BS) there is an \(H^1\) solution of (NLS) which blows up exactly at these points and concentrates there the masses \(\|Q_i\|^2\), without residual mass (Theorem, p. 225; Corollary 3, p. 227). The states \(W_m\) are complex and not radial. For such profiles [Mer] has only a remark without proof ("We only need that the functions \(Q_i\) are solutions of Eq. (5) and decrease exponentially at infinity", Remark 2, p. 225). So we give a proof for arbitrary bound states. It replaces the compactness argument of [Mer] by a fixed point argument. (For multi-solitons built on arbitrary bound states see also Côte and Le Coz [CLC], Theorem 1.)

**Lemma 7.1 (multi-point blow-up for arbitrary bound states).** *Let \(d\ge1\) and let \(W_1,\dots,W_k\) be bound states. There is \(\delta_0<\infty\) such that for all points \(x_1,\dots,x_k\in\mathbb R^d\) with \(|x_i-x_j|\ge\delta_0\) (\(i\ne j\)) there is a solution \(u\in C([-1,0);H^1(\mathbb R^d))\) of (NLS) with*

\[ \Big\|u(t)-\sum_{i=1}^ku_{W_i}(t,\cdot-x_i)\Big\|_{H^1}\to0\qquad(t\uparrow0),\qquad u_{W_i}\text{ from (2.1)}. \tag{7.1}\]

*Moreover \(\|\nabla u(t)\|\to\infty\) and \(|u(t)|^2dx\rightharpoonup\sum_iM(W_i)\delta_{x_i}\) as \(t\uparrow0\), and \(\|u(t)\|^2=\sum_iM(W_i)\).*

(For arbitrary distinct points \(x_i\) apply this to the points \(\lambda x_i\) with a large \(\lambda\) and take \(\lambda^{d/2}u(\lambda^2t,\lambda x)\); the masses do not change.)

*Proof.* For \(k=1\) take \(u=u_{W_1}(t,\cdot-x_1)\) (Proposition 2.1). Let \(k\ge2\). Let \(\nu=\min(1,p-1)\), \(\sigma=p+1\), \(\sigma'=\frac{p+1}p\), \(\vartheta=\frac d{d+2}\in(0,1)\) and \(F(z)=|z|^{p-1}z\). Then \(d(\frac12-\frac1\sigma)=\vartheta\), \(p\vartheta=2-\vartheta\), \(\frac1{\sigma'}=\frac p\sigma\), and

\[ \|e^{it\Delta}f\|_{L^\sigma}\le|t|^{-\vartheta}\|f\|_{L^{\sigma'}}. \tag{7.2}\]

As a map of \(\mathbb R^2\), \(F\) is of class \(C^1\), and \(DF\) is homogeneous of degree \(p-1\) and smooth outside \(0\). So

\[ |DF(z)|\le C|z|^{p-1},\qquad|DF(z)-DF(\tilde z)|\le C|z-\tilde z|^\nu(|z|+|\tilde z|)^{p-1-\nu}. \tag{7.3}\]

By [Caz], Theorem 8.1.1, there are \(A_0,c_0>0\) with \(|W_i(y)|+|\nabla W_i(y)|+|y||W_i(y)|\le A_0e^{-c_0|y|}\) for all \(i\). Put \(V_i(t,x)=u_{W_i}(t,x-x_i)\), \(V=\sum_iV_i\), \(\delta=\min_{i\ne j}|x_i-x_j|\), \(\gamma=\frac{c_0\delta}4\), \(\gamma'=\nu\gamma\), and assume \(\gamma'\ge1\). Always \(-1\le t<0\). \(C\) denotes constants which depend only on \(d,k,A_0,c_0\), not on the points \(x_i\). By Proposition 2.1 and translation invariance the \(V_i\) solve (NLS), and by the formula for \(\nabla u_W\) in the proof of Proposition 2.1

\[ |V_i(t,x)|\le A_0|t|^{-\frac d2}e^{-c_0|x-x_i|/|t|},\qquad|\nabla V_i(t,x)|\le A_0|t|^{-\frac d2-1}e^{-c_0|x-x_i|/|t|}, \]
\[ \|V_i(t)\|_{L^\sigma}\le C|t|^{-\vartheta},\qquad\|\nabla V_i(t)\|_{L^\sigma}\le C|t|^{-1-\vartheta}. \tag{7.4}\]

*The error of \(V\).* For \(G=F(V)-\sum_iF(V_i)\) we have

\[ \|G(t)\|_{L^{\sigma'}}\le C|t|^{-2+\vartheta}e^{-\gamma/|t|},\qquad\|\nabla G(t)\|_{L^{\sigma'}}\le C|t|^{-3+\vartheta}e^{-\gamma'/|t|}. \tag{7.5}\]

First estimate: given \(x\), let \(x_i\) be one of the points nearest to \(x\). For \(j\ne i\), \(|x-x_j|\ge\frac\delta2\), so \(|V_j(t,x)|\le A_0|t|^{-d/2}e^{-\gamma/|t|}e^{-c_0|x-x_j|/(2|t|)}\). By (7.3), \(|G|\le C\big(\sum_l|V_l|\big)^{p-1}\sum_{j\ne i}|V_j|\le C|t|^{-2-\frac d2}e^{-\gamma/|t|}\sum_je^{-c_0|x-x_j|/(2|t|)}\), and \(-2-\frac d2+\frac d{\sigma'}=-2+\vartheta\). Second estimate: \(\nabla G=\sum_i\big(DF(V)-DF(V_i)\big)\nabla V_i\), so by (7.3) \(|\nabla G|\le C\sum_{i\ne j}|V_j|^\nu\big(\sum_l|V_l|\big)^{p-1-\nu}|\nabla V_i|\). As \(\nu\le1\) and \(|x-x_i|+|x-x_j|\ge\delta\),

\[ |V_j|^\nu|\nabla V_i|\le C|t|^{-\frac{d\nu}2-\frac d2-1}e^{-\nu c_0(|x-x_i|+|x-x_j|)/|t|}\le C|t|^{-\frac{d\nu}2-\frac d2-1}e^{-2\gamma'/|t|}e^{-\nu c_0|x-x_i|/(2|t|)}. \]

Hence \(|\nabla G|\le C|t|^{-3-\frac d2}e^{-2\gamma'/|t|}\sum_ie^{-\nu c_0|x-x_i|/(2|t|)}\), which gives the second estimate.

*An integral.* With \(y=\frac1{|t'|}-\frac1{|t|}\) we have \(|t-t'|=|t||t'|y\) and \(|dt'|=|t'|^2dy\). So for \(\gamma>0\)

\[ \int_t^0|t-t'|^{-\vartheta}|t'|^{-2+\vartheta}e^{-\gamma/|t'|}dt'=|t|^{-\vartheta}e^{-\gamma/|t|}\int_0^\infty y^{-\vartheta}e^{-\gamma y}dy=C\gamma^{\vartheta-1}|t|^{-\vartheta}e^{-\gamma/|t|}. \tag{7.6}\]

If \(|t'|^{-2+\vartheta}\) is replaced by \(|t'|^{-3+\vartheta}\), there is one more factor \(\frac1{|t'|}=y+\frac1{|t|}\), and for \(\gamma\ge1\), \(|t|\le1\) the integral is \(\le C\gamma^{\vartheta-1}|t|^{-1-\vartheta}e^{-\gamma/|t|}\).

*The fixed point.* Since \(i\partial_tV+\Delta V=-\sum_iF(V_i)=G-F(V)\), the function \(u=V+w\) solves (NLS) if and only if \(i\partial_tw+\Delta w+h(w)=0\) with \(h(w)=F(V+w)-F(V)+G\). We solve

\[ w(t)=\mathcal K(w)(t):=-i\int_t^0e^{i(t-t')\Delta}h(w)(t')\,dt',\qquad-1\le t<0. \tag{7.7}\]

Let \(\mathcal B\) be the set of all \(w\in C([-1,0);L^\sigma)\) with

\[ \|w(t)\|_{L^\sigma}\le|t|^{-\vartheta}e^{-\gamma/|t|},\qquad\|\nabla w(t)\|_{L^\sigma}\le|t|^{-1-\vartheta}e^{-\gamma'/|t|}\qquad(-1\le t<0), \]

with the distance \(\operatorname{dist}(w,\tilde w)=\sup_t|t|^\vartheta e^{\gamma/|t|}\|w(t)-\tilde w(t)\|_{L^\sigma}\). \(\mathcal B\) is complete (\(L^\sigma\) is reflexive, so the bound for \(\nabla w\) is preserved under limits). For \(w,\tilde w\in\mathcal B\), (7.3), (7.4), Hölder's inequality and \(p\vartheta=2-\vartheta\) give

\[ \|h(w)-h(\tilde w)\|_{L^{\sigma'}}\le C\big(\|V\|_{L^\sigma}+\|w\|_{L^\sigma}+\|\tilde w\|_{L^\sigma}\big)^{p-1}\|w-\tilde w\|_{L^\sigma}\le C|t|^{-2+\vartheta}e^{-\gamma/|t|}\operatorname{dist}(w,\tilde w), \]
\[ \|\nabla(h(w)-G)\|_{L^{\sigma'}}\le\|DF(V+w)\nabla w\|_{L^{\sigma'}}+\|(DF(V+w)-DF(V))\nabla V\|_{L^{\sigma'}}\le C|t|^{-3+\vartheta}e^{-\gamma'/|t|}. \]

With \(h(0)=G\) and (7.5) it follows that \(\|h(w)\|_{L^{\sigma'}}\le C|t|^{-2+\vartheta}e^{-\gamma/|t|}\) and \(\|\nabla h(w)\|_{L^{\sigma'}}\le C|t|^{-3+\vartheta}e^{-\gamma'/|t|}\). Now (7.2) and (7.6) give

\[ \|\mathcal K(w)(t)\|_{L^\sigma}\le C\gamma^{\vartheta-1}|t|^{-\vartheta}e^{-\gamma/|t|},\qquad\|\nabla\mathcal K(w)(t)\|_{L^\sigma}\le C\gamma'^{\,\vartheta-1}|t|^{-1-\vartheta}e^{-\gamma'/|t|}, \]
\[ \operatorname{dist}(\mathcal K(w),\mathcal K(\tilde w))\le C\gamma^{\vartheta-1}\operatorname{dist}(w,\tilde w), \]

and \(\mathcal K(w)\in C([-1,0);L^\sigma)\) by dominated convergence. As \(\vartheta<1\), \(\mathcal K\) is a contraction of \(\mathcal B\) if \(\delta\ge\delta_0\) with \(\delta_0\) large. Let \(w\) be its fixed point and \(u=V+w\).

*Conclusion.* The pair \((\sigma,\sigma)\) is admissible (\(\frac2\sigma+\frac d\sigma=\frac d2\)). By Strichartz' inequality \(w\in C([-1,0);H^1)\) and

\[ \|w(t)\|_{H^1}\le C\Big(\int_t^0\|h(w)(t')\|_{W^{1,\sigma'}}^{\sigma'}dt'\Big)^{1/\sigma'}\to0\qquad(t\uparrow0). \]

This is (7.1), and \(u\in C([-1,0);H^1)\) solves (NLS). For \(i\ne j\) the products \(V_i\overline{V_j}\) and \(\nabla V_i\cdot\nabla\overline{V_j}\) tend to \(0\) in \(L^1\) by (7.4), because \(|x-x_i|+|x-x_j|\ge\delta\). So by Proposition 2.1 \(|V(t)|^2dx\rightharpoonup\sum_iM(W_i)\delta_{x_i}\) and \(\|\nabla V(t)\|\to\infty\), and by (7.1) the same is true for \(u\). The mass of \(u\) is constant, so it is \(\sum_iM(W_i)\). ∎

We use Lemma 7.1 with \(W_i\in\{Q\}\cup\{W_m:m\ge m_d\}\) (several \(W_i\) may be equal) and any points with large mutual distances. So every element of
~~~~

**Place:** Section 1.3, title of Corollary 5.

OLD:

~~~~text
**Corollary 5 (total mass; uses a theorem of Merle).**
~~~~

NEW:

~~~~text
**Corollary 5 (total mass; the multi-point construction is due to Merle, see Lemma 7.1).**
~~~~

**Place:** Section 0, bullet "Corollary 5".

OLD:

~~~~text
* **Corollary 5** (with Merle's theorem of 1990). The total masses
~~~~

NEW:

~~~~text
* **Corollary 5** (with Merle's construction of 1990; Section 7 contains a proof which covers profiles that are not radial). The total masses
~~~~

**Place:** References, new entry before [Col].

OLD:

~~~~text
* [Col] J. Colliander,
~~~~

NEW:

~~~~text
* [CLC] R. Côte, S. Le Coz, *High-speed excited multi-solitons in nonlinear Schrödinger equations*, arXiv:1007.3034v2; J. Math. Pures Appl. 96 (2011), 135–166. Theorem 1 read (arXiv version).
* [Col] J. Colliander,
~~~~


---

## C2. Theorem 1: the function U

**Kind:** minor

$`U\equiv(3/2)^{d/4}`$ is also a positive radial solution. The solution in $`H^1`$ is meant, as in (G1) of Section 5.1.

**Place:** Section 1.3, Theorem 1.

OLD:

~~~~text
Let \(U\) be the positive radial solution of \(-\Delta U+\frac32U=U^{p}\), \(p=1+\frac4d\), on \(\mathbb R^{d-1}\), and
~~~~

NEW:

~~~~text
Let \(U\) be the positive radial solution in \(H^1(\mathbb R^{d-1})\) of \(-\Delta U+\frac32U=U^{p}\), \(p=1+\frac4d\) (it is unique, see (G1) in 5.1), and
~~~~


---

## C3. Corollary 4: range of m, and the statement for all m

**Kind:** minor

$`M_m`$ is defined for $`m\ge m_d`$ only. Section 0 speaks of "almost every" $`m`$, while Corollary 4 speaks of $`m\in Nℕ`$ only. The statement for all $`m`$ is true with data in $`\Sigma`$; it is added with its proof.

**Place:** Section 1.3, Corollary 4, first sentence.

OLD:

~~~~text
Let \(M_m=M(W_m)\) with \(W_m\) from Theorem 1, or from Theorem 2 if \(d=2\).*
~~~~

NEW:

~~~~text
Let \(M_m=M(W_m)\), \(m\ge m_d\), with \(W_m\) from Theorem 1, or from Theorem 2 if \(d=2\) (then \(m_2:=1\)).*
~~~~

**Place:** Corollary 4(b).

OLD:

~~~~text
the set of all \(m\in N\mathbb N\) with \(M_m\in F+q\mathbb Z\) has density zero in \(N\mathbb N\).*
~~~~

NEW:

~~~~text
the set of all \(m\in N\mathbb N\), \(m\ge m_d\), with \(M_m\in F+q\mathbb Z\) has density zero in \(N\mathbb N\). The set of all integers \(m\ge m_d\) with \(M_m\in F+q\mathbb Z\) has density zero in \(\mathbb N\), and for every \(m\ge m_d\) the mass \(M_m\) is concentrated at one point, without residual mass, by a solution \(u\in C([0,1);\Sigma)\) of the form (2.1).*
~~~~

**Place:** Section 3, proof of Corollary 4.

OLD:

~~~~text
By Theorem 1, \(\varepsilon_j=c_d'/(Nj)+o(1/j)\) is positive for large \(j\) and tends to \(0\).
~~~~

NEW:

~~~~text
By Theorem 1, \(\varepsilon_j=c_d'/(Nj)+o(1/j)\) is positive for large \(j\) and tends to \(0\). For all integers \(m\ge m_d\) apply the lemma in the same way to \(j\mapsto M_j\); here \(W_m\in\Sigma\) by Remark 5.9, and Proposition 2.1 gives the solution \(u(t)=u_{W_m}(t-1)\) in \(C([0,1);\Sigma)\).
~~~~

**Place:** Same proof, a cross-reference.

OLD:

~~~~text
The last two sentences of (b) are the cases \(q=\|Q\|^2\), \(F=\{0\}\), and general \(q,F\)
~~~~

NEW:

~~~~text
The paragraph after (b) follows from (b) with \(q=\|Q\|^2\), \(F=\{0\}\), and with general \(q,F\)
~~~~


---

## C4. Sentence on c_d/‖Q‖² after Lemma 3.1

**Kind:** minor

The old sentence says "we do not know", but Sections 6.3 and 12 contain numerical values.

**Place:** Section 3, after Lemma 3.1.

OLD:

~~~~text
we do not know whether \(c_d/\|Q\|^2\) is an integer, except for \(d=2\), where it is \(3.7203\ldots\)
~~~~

NEW:

~~~~text
we have no proof that \(c_d/\|Q\|^2\) is not an integer, except for \(d=2\), where it is \(3.7203\ldots\) (Theorem 3(a)). Numerically, without certification, it is \(3.5765\) for \(d=3\) and \(3.4864\) for \(d=4\) (Section 12 and 6.3).
~~~~


---

## C5. Section 0, first paragraph: scope

**Kind:** minor

The summary did not repeat the restrictions which are made in Sections 1.2 and 9. The label "Verdict" is a word of the working process. (The new text was extended after the version of 06:18 UTC: it now says that the solutions are special ones, and what is known about stable blow-up.)

**Place:** Section 0, first paragraph.

OLD:

~~~~text
**Verdict: PARTIAL-CLAIM.** The first half of the question ("is the concentrated mass of the form \(k\|Q\|_2^2\), \(k\in\mathbb Z_+\)?") is answered in the **negative for every dimension \(d\ge 2\)**, with data in the Schwartz class.
~~~~

NEW:

~~~~text
The first half of the question, in the form quoted in [BRZ] and [RSZ] ("is the concentrated mass of the form \(k\|Q\|_2^2\), \(k\in\mathbb Z_+\)?", \(Q\) the ground state; we have not seen Bourgain's text), is answered in the **negative for every dimension \(d\ge 2\)**, with data in the Schwartz class: there are blow-up solutions whose concentrated mass is not an integer multiple of \(\|Q\|_2^2\). The solutions used for this are special ones (pseudo-conformal transforms of bound states) and must be expected to be unstable. We say nothing about generic or stable blow-up; for data with mass slightly above \(\|Q\|_2^2\) the concentrated mass is exactly \(\|Q\|_2^2\) (Merle and Raphaël 2005, see Section 9). The examples do not contradict the conjecture of Merle and Raphaël that each blow-up point carries at least the mass \(\|Q\|_2^2\) (Section 9).
~~~~


---

## C6. Section 1.2: quotation from [BRZ] and reference number

**Withdrawn.** Its content is contained in C14.


---

## C7. Lemma 5.1(b): the group

**Kind:** minor

Compactness of the group and the existence of the average were used without naming the group.

**Place:** Section 5.2, proof of Lemma 5.1(b), first place.

OLD:

~~~~text
They generate a compact group \(\mathcal G\) of real-linear isometries which leave \(\mathcal E\) invariant, and the space of fixed points of \(\mathcal G\) is \(\{e^{im\theta}g:g\in H_m\}\).
~~~~

NEW:

~~~~text
Call the first map \(T_\alpha\) and the last one \(\mathcal C\). Then \(\mathcal C^2=1\), \(\mathcal CT_\alpha\mathcal C=T_{-\alpha}\), and both commute with the maps given by \(O\in O(d-2)\). So we have a strongly continuous representation of the compact group \(\mathcal G=O(2)\times O(d-2)\) (\(\mathcal G=O(2)\) if \(d=2\)) by real-linear isometries of \(H^1(\mathbb R^d;\mathbb C)\) which leave \(\mathcal E\) invariant. Invariance under all \(T_\alpha\) means \(\Phi=e^{im\theta}g(\rho,z)\) with a complex function \(g\); invariance under \(O(d-2)\) means that \(g\) depends on \(z\) only through \(|z|\); invariance under \(\mathcal C\) means that \(g\) is real. So by (a) the space of fixed points of \(\mathcal G\) is \(\{e^{im\theta}g:g\in H_m\}\).
~~~~

**Place:** Same proof, second place.

OLD:

~~~~text
Averaging over \(\mathcal G\) gives \(D\mathcal E(W)\Phi=D\mathcal E(W)\bar\Phi\) with a fixed point \(\bar\Phi\), and this is \(0\) because \(DE_m(f)=0\).
~~~~

NEW:

~~~~text
Averaging with respect to the Haar probability measure of \(\mathcal G\) gives \(D\mathcal E(W)\Phi=D\mathcal E(W)\bar\Phi\) with \(\bar\Phi=\int_{\mathcal G}g\Phi\,dg\in H^1\). \(\bar\Phi\) is a fixed point, so \(\bar\Phi=e^{im\theta}g_0\) with \(g_0\in H_m\), and \(D\mathcal E(W)\bar\Phi=2\pi m\,DE_m(f)g_0=0\).
~~~~


---

## C8. Section 4.3: W is in H¹(ℝ²)

**Kind:** minor

It was not said why the classical gradient on $`ℝ^2\setminus\{0\}`$ is the weak gradient on $`ℝ^2`$.

**Place:** Section 4.3.

OLD:

~~~~text
\(W=e^{im\theta}R\) is bounded, \(\int|\nabla W|^2=2\pi(D+m^2H)<\infty\), and \(W\) solves (BS) classically in \(\mathbb R^2\setminus\{0\}\). It is a weak solution in \(\mathbb R^2\): for
~~~~

NEW:

~~~~text
\(W=e^{im\theta}R\) is bounded, \(\int|\nabla W|^2=2\pi(D+m^2H)<\infty\), and \(W\) solves (BS) classically in \(\mathbb R^2\setminus\{0\}\). \(\nabla W\) is also the weak gradient of \(W\) on \(\mathbb R^2\), so \(W\in H^1(\mathbb R^2)\): for \(\varphi\in C_c^\infty(\mathbb R^2)\) and the cut-offs \(\eta_\delta\) of the next sentence, \(\int|W\varphi\nabla\eta_\delta|\le\|W\varphi\|_{L^\infty}\|\nabla\eta_\delta\|_{L^1}\le C\delta\to0\). \(W\) is a weak solution of (BS) in \(\mathbb R^2\): for
~~~~


---

## C9. The constant c_2'

**Kind:** minor

(5.15) is a formula for the number $`\Sigma`$, and $`c_d'=2\sqrt2\,\pi\Sigma`$. For $`d=2`$ there is a closed form. Proof: $`k^2=\frac32`$, $`U=\sqrt3\,\mathrm{sech}(kx)`$; $`a=3\int x^2\mathrm{sech}^2(kx)dx=3k^{-3}\cdot\frac{\pi^2}6=\frac{\pi^2}{2k^3}`$; $`b=\frac6k`$; $`e=3k^{-1}\int y^2\mathrm{sech}^2y\tanh^2y\,dy=\frac4k\int_0^\infty y(1-\tanh^3y)dy=\frac4k\big(\frac{\pi^2}{24}+\frac12\big)=\frac1k\big(\frac{\pi^2}6+2\big)`$, because $`1-\tanh^3y=(1-\tanh y)+\tanh y\,\mathrm{sech}^2y`$. (5.15) with $`d=2`$ gives $`\Sigma=\frac7{24}a-\frac1{12}b+\frac e{12}=\frac1k\big[\frac{7\pi^2}{72}-\frac12+\frac{\pi^2}{72}+\frac16\big]=\frac{\pi^2-3}{9k}=\frac{\sqrt6}{27}(\pi^2-3)`$, so $`c_2'=\frac{4\sqrt3\,\pi}{27}(\pi^2-3)`$. The states of Theorems 1 and 2 are not shown to be the same, so the old comparison was not a consistency check; what follows from Remark 4.5 is said in the new text.

**Place:** Section 1.3, after Theorem 1.

OLD:

~~~~text
(An exact formula for \(c'_d\) is (5.15). For \(d=2\): \(c_2=8\sqrt3\,\pi\).)
~~~~

NEW:

~~~~text
(An exact formula is \(c_d'=2\sqrt2\,\pi\Sigma\) with the number \(\Sigma\) in (5.15). For \(d=2\): \(c_2=8\sqrt3\,\pi\), \(c_2'=\frac{4\sqrt3\,\pi}{27}(\pi^2-3)=5.5378\ldots\).)
~~~~

**Place:** Remark 5.10.

OLD:

~~~~text
(5.15) gives \(c_2'=5.5378\ldots\), which is between \(c_2/12=3.62\ldots\) and the bound \(8\sqrt3\,\pi/3=14.51\ldots\) from Theorem 2.
~~~~

NEW:

~~~~text
with \(k=\sqrt{3/2}\) we have \(a=\frac{\pi^2}{2k^3}\), \(b=\frac6k\), \(e=\frac1k\big(\frac{\pi^2}6+2\big)\), so (5.15) gives \(\Sigma=\frac{\sqrt6}{27}(\pi^2-3)\) and \(c_2'=\frac{4\sqrt3\,\pi}{27}(\pi^2-3)=5.5378\ldots\); the lower bound of 5.8 is \(c_2/12=3.62\ldots\). We do not prove that the states of Theorems 1 and 2 coincide. By Remark 4.5 the state of Theorem 2 has at most the mass of the state of Theorem 1. So for \(m\to\infty\) the mass in Theorem 2 is \(\le8\sqrt3\,\pi m+\frac{c_2'}m+o(\frac1m)\), which is better than the explicit bound of Theorem 2, where the coefficient of \(\frac1m\) is \(8\sqrt3\,\pi/3=14.51\ldots\).
~~~~


---

## C10. Notation used twice in Section 5

**Kind:** minor

$`X`$ was a number and a point of $`ℝ^2`$; $`\Delta`$ acts in the variables $`(\rho,z)`$ in 5.4 and 5.9; $`\Sigma`$ is a number in 5.7–5.10 and a space in 1.1.

**Place:** Section 5.3, proof of Lemma 5.2, case $`k=0`$.

OLD:

~~~~text
on \(\{|X|<1\}\times\mathbb R^{d-2}\subset\mathbb R^2\times\mathbb R^{d-2}\) to \(\Phi(X,z)=f(|X|,z)\)
~~~~

NEW:

~~~~text
on \(\{\xi\in\mathbb R^2:|\xi|<1\}\times\mathbb R^{d-2}\) to \(\Phi(\xi,z)=f(|\xi|,z)\)
~~~~

**Place:** Section 5.4, proof of (5.6).

OLD:

~~~~text
(5.6): integrating by parts, \(DE_m(Z_\tau)g=
~~~~

NEW:

~~~~text
(5.6): integrating by parts (here and in 5.9 \(\Delta=\partial_\rho^2+\Delta_z\) is the Laplacian in the \(d-1\) variables \((\rho,z)\)), \(DE_m(Z_\tau)g=
~~~~

**Place:** Section 5.7, after the statement of Lemma 5.8.

OLD:

~~~~text
*Proof.* In both cases \(\tau\to\sqrt2\) as \(m\to\infty\).
~~~~

NEW:

~~~~text
(In 5.7, 5.8, in the first two formulas of 5.9, in Remark 5.10 and in the remark after Theorem 1 \(\Sigma\) is the number (5.13), not the space of 1.1.)

*Proof.* In both cases \(\tau\to\sqrt2\) as \(m\to\infty\).
~~~~


---

## C11. Quotation from [BW], p. 198

**Withdrawn.** Its content is contained in C14.


---

## C12. Remark 4.4

**Kind:** typo

A leftover of the working process.

**Place:** Remark 4.4.

OLD:

~~~~text
\(M_{m+1}-M_m\to8\sqrt3\,\pi=43.5311\ldots\); so the constant proposed there is correct, and \(8\sqrt3\,\pi/\|Q\|^2=3.72032\ldots\) by Theorem 3.
~~~~

NEW:

~~~~text
By Theorem 2 \(M_{m+1}-M_m\to8\sqrt3\,\pi=43.5311\ldots\), and \(8\sqrt3\,\pi/\|Q\|^2=3.72032\ldots\) by Theorem 3.
~~~~


---

## C13. Section 6.1: digits of the fourth mass

**Kind:** typo

The certified enclosures of the two programs are $`[367.36207910755491,\ 367.36207910756398]`$ and $`[367.36207910755491,\ 367.36207910756509]`$, so only the digits $`367.3620791075`$ are determined. (The quotients in Theorem 3 are not affected; they were computed from the enclosures.)

**Place:** Section 6.1, displayed list of the masses.

OLD:

~~~~text
\quad367.36207910755\ldots \]
~~~~

NEW:

~~~~text
\quad367.3620791075\ldots \]
~~~~


---

# Part II. Corrections C14–C39 and one optional addition


---

## C14. The formula k‖Q‖²: what is documented

**Kind:** gap in the presentation (no mathematics). Replaces C6 and C11.

**Sections:** §1.2; §9, "Not settled", item 8 (v2: item 10); §11, "Integer multiples"

The note answers the question in the form $`k\|Q\|^2`$. The reader must know how well this form is documented: it is known to us only from two papers with common authors, which name two sources (one of them, [BW], is available and contains no formula), and which continue with the precise conjecture of Merle and Raphaël, where no integer occurs. The first arXiv version of [RSZ] and the paper [CSZ] do not contain the formula. The quotation from [BW] was cut at both ends without a mark. "First half" and "second half" of the question are now defined.

**Place:** version 2, line 38. (this text for version 2)

OLD:

~~~~text
Barbu, Röckner and Zhang write ([BRZ], p. 3): "In [10], Bourgain raised an open problem on the quantization property of blow-up solutions, namely, whether the concentration of mass is of the form \(k\|Q\|^2_{L^2}\), \(k\in\mathbb Z_+\)." The same sentence is in [RSZ], pp. 519–520. Reference [10] there is J. Bourgain, *Problems in Hamiltonian PDE's*, GAFA 2000, Special Volume, Part I, 32–56. We had access only to the first two pages of that article, which do not contain the question. So we cannot say whether Bourgain's text has a restriction on \(d\) or on the class of data; we treat the question as quoted. (The reports in the literature are not uniform: Cao, Su and Zhang ([CSZ], p. 2) speak of "The famed mass quantization conjecture, posed by Bourgain [6] and Merle-Raphaël [43]", in which each bubble "concentrates a mass of no less than \(\|Q\|^2_{L^2}\)"; there is no integer in this version, and our examples do not contradict it.) In [BW], p. 198, Bourgain and Wang write (every \(d\)): "one believes that the \(L^2\)-mass going into the blowup is quantized and the blowup solution looks like a superposition of finitely many solutions blowing up at single points", without a formula.
~~~~

NEW:

~~~~text
Barbu, Röckner and Zhang write ([BRZ], p. 3): "In [10], Bourgain raised an open problem on the quantization property of blow-up solutions, namely, whether the concentration of mass is of the form \(k\|Q\|^2_{L^2}\), \(k\in\mathbb Z_+\). See also [11]." There [10] is J. Bourgain, *Problems in Hamiltonian PDE's*, GAFA 2000, Special Volume, Part I, 32–56, and [11] is [BW]. The same two sentences, with other reference numbers, are in [RSZ], pp. 519–520. Both papers go on: Merle and Raphaël "formulated precisely the mass quantization conjecture". In this precise form a blow-up solution decomposes into a singular part and an \(L^2\) residual, and the singular part consists of "multiple bubbles, each of which concentrates a mass of no less than \(\|Q\|^2_{L^2}\) at the blow-up point" ([BRZ], p. 3). There is no integer in this form, and our examples do not contradict it; they answer only the question about integer multiples. The formula \(k\|Q\|^2\) is not in the first arXiv version [RSZ1], which says that the mass "is quantized at each singularity", refers for this to [MR] and [BW], and does not cite the article of 2000. Cao, Su and Zhang ([CSZ], p. 2) attribute only the form without an integer to both sources; they call it "The famed mass quantization conjecture, posed by Bourgain [6] and Merle-Raphaël [43]". (These papers have authors in common. Outside this group we found only texts which cite the article of 2000 for another problem, the blow-up rate: [Ra], p. 22, and Kwak and Kwon, arXiv:2602.21968v2. Merle and Raphaël, Invent. Math. 156 (2004), Remark 7, say that it "mentions a number of open problems regarding blow up phenomenon for critical (NLS)".) We had access only to the first two pages of Bourgain's article, which do not contain the question. So we cannot say whether his text contains the formula \(k\|Q\|^2\), or a restriction on \(d\) or on the class of data; we treat the question as it is quoted in [BRZ] and [RSZ].

In [BW], p. 198, Bourgain and Wang write (every \(d\)): "Among the several conjectures (based in particular on numerics), one believes that the \(L^2\)-mass going into the blowup is quantized and the blowup solution looks like a superposition of finitely many solutions blowing up at single points and outside which it remains smooth", without a formula. Merle and Raphaël write ([MR], p. 5 of the preprint): "It was conjectured -at least in the stable regime- that this focused mass is quantized."

In this note, "the first half of the question" is the question whether every concentrated mass is of the form \(k\|Q\|^2\); "the second half" is the question of the stability of the blow-up solutions of [BW] (Section 10).
~~~~

**Place:** version 1, line 36. (this text for version 1)

OLD:

~~~~text
Barbu, Röckner and Zhang write ([BRZ], p. 3): "In [10], Bourgain raised an open problem on the quantization property of blow-up solutions, namely, whether the concentration of mass is of the form \(k\|Q\|^2_{L^2}\), \(k\in\mathbb Z_+\)." The same sentence is in [RSZ], pp. 519–520. Reference [10] there is J. Bourgain, *Problems in Hamiltonian PDE's*, GAFA 2000, Special Volume, Part I, 32–56. We had access only to the first two pages of that article, which do not contain the question. So we cannot say whether Bourgain's text has a restriction on \(d\) or on the class of data; we treat the question as quoted. In [BW], p. 198, Bourgain and Wang write (every \(d\)): "one believes that the \(L^2\)-mass going into the blowup is quantized and the blowup solution looks like a superposition of finitely many solutions blowing up at single points", without a formula.
~~~~

NEW:

~~~~text
Barbu, Röckner and Zhang write ([BRZ], p. 3): "In [10], Bourgain raised an open problem on the quantization property of blow-up solutions, namely, whether the concentration of mass is of the form \(k\|Q\|^2_{L^2}\), \(k\in\mathbb Z_+\). See also [11]." There [10] is J. Bourgain, *Problems in Hamiltonian PDE's*, GAFA 2000, Special Volume, Part I, 32–56, and [11] is [BW]. The same two sentences, with other reference numbers, are in [RSZ], pp. 519–520. Both papers go on: Merle and Raphaël "formulated precisely the mass quantization conjecture". In this precise form a blow-up solution decomposes into a singular part and an \(L^2\) residual, and the singular part consists of "multiple bubbles, each of which concentrates a mass of no less than \(\|Q\|^2_{L^2}\) at the blow-up point" ([BRZ], p. 3). There is no integer in this form, and our examples do not contradict it; they answer only the question about integer multiples. The formula \(k\|Q\|^2\) is not in the first arXiv version [RSZ1], which says that the mass "is quantized at each singularity", refers for this to [MR] and [BW], and does not cite the article of 2000. Cao, Su and Zhang ([CSZ], p. 2) attribute only the form without an integer to both sources; they call it "The famed mass quantization conjecture, posed by Bourgain [6] and Merle-Raphaël [43]". (These papers have authors in common. Outside this group we found only texts which cite the article of 2000 for another problem, the blow-up rate: [Ra], p. 22, and Kwak and Kwon, arXiv:2602.21968v2. Merle and Raphaël, Invent. Math. 156 (2004), Remark 7, say that it "mentions a number of open problems regarding blow up phenomenon for critical (NLS)".) We had access only to the first two pages of Bourgain's article, which do not contain the question. So we cannot say whether his text contains the formula \(k\|Q\|^2\), or a restriction on \(d\) or on the class of data; we treat the question as it is quoted in [BRZ] and [RSZ].

In [BW], p. 198, Bourgain and Wang write (every \(d\)): "Among the several conjectures (based in particular on numerics), one believes that the \(L^2\)-mass going into the blowup is quantized and the blowup solution looks like a superposition of finitely many solutions blowing up at single points and outside which it remains smooth", without a formula. Merle and Raphaël write ([MR], p. 5 of the preprint): "It was conjectured -at least in the stable regime- that this focused mass is quantized."

In this note, "the first half of the question" is the question whether every concentrated mass is of the form \(k\|Q\|^2\); "the second half" is the question of the stability of the blow-up solutions of [BW] (Section 10).
~~~~

**Place:** version 1, line 660; version 2, line 667.

OLD:

~~~~text
We have not seen the original text of Bourgain's problem (GAFA 2000). If it contains a restriction
~~~~

NEW:

~~~~text
We have not seen the original text of Bourgain's problem (GAFA 2000; only its first two pages are open). The formula \(k\|Q\|^2\) is known to us only from [BRZ] and [RSZ]; [CSZ], with two of the authors of [RSZ], attributes to the same text only the statement that each bubble carries a mass "of no less than" \(\|Q\|^2\). If the original text has no formula, or if it contains a restriction
~~~~

**Place:** version 1, line 705; version 2, line 712.

OLD:

~~~~text
is known to us only from [BRZ] and [RSZ]. We found no text which says that excited states answer it, and no proof that the mass of some bound state is not an integer multiple of \(\|Q\|^2\).
~~~~

NEW:

~~~~text
is known to us only from [BRZ] and [RSZ]; [RSZ1] and [CSZ], partly by the same authors, do not contain it. Numerical values which are not integers are in the literature: \(6.6\) for the first radial excited state (\(d=2\), Fibich, Gavish and Wang [FGW], p. 207) and \(4.12,\ 7.65,\dots\) for vortex states ([FG], Table I). In [FGW] the explicit solution (2.1) with the first excited state is even used to show that the constant \(\alpha^*\) of Merle and Raphaël is at most \(5.6\,\|Q\|^2\). But we found no text which connects these values with the question about \(k\|Q\|^2\), and no proof that the mass of some bound state is not an integer multiple of \(\|Q\|^2\).
~~~~


---

## C15. Proposition 8: complete proof

**Kind:** gap in the presentation (the proof was a sketch and had no reference)

**Sections:** §8, proof of Proposition 8

The reduction to finitely many variables is written out, and the Łojasiewicz inequality is cited.

**Place:** version 1, line 637; version 2, line 641.

OLD:

~~~~text
*Proof.* On the real Hilbert space \(\mathsf X=H^1(\mathbb R^2;\mathbb C)\) let \(\mathcal E(W)=\frac12\|W\|_{H^1}^2-\frac14\int|W|^4\), a continuous polynomial. For a critical point \(W_0\), \(D^2\mathcal E(W_0)=I-K\) with \(K\) compact (\(W_0\) is bounded and tends to \(0\) at infinity). By the analytic Lyapunov–Schmidt reduction there are a neighbourhood \(\mathcal O\) of \(W_0\) and a real-analytic function \(g\) near \(0\) in the finite-dimensional space \(\ker D^2\mathcal E(W_0)\) such that to each critical point \(W\in\mathcal O\) of \(\mathcal E\) there belongs a critical point \(\xi\) of \(g\) with \(\mathcal E(W)=g(\xi)\), and \(g(0)=\mathcal E(W_0)\). By the Łojasiewicz inequality \(|g(\xi)-g(0)|^\theta\le C|\nabla g(\xi)|\) near \(0\), so \(\mathcal E(W)=\mathcal E(W_0)\) for all critical points \(W\) in a (smaller) neighbourhood of \(W_0\). As \(\mathsf X\) is separable, countably many such neighbourhoods cover the set of critical points. So \(\mathcal E\) takes only countably many values on it, and \(M(W)=2\mathcal E(W)\) for bound states. ∎
~~~~

NEW:

~~~~text
*Proof.* On the real Hilbert space \(\mathsf X=H^1(\mathbb R^2;\mathbb C)\) let \(\mathcal E(W)=\frac12\|W\|_{H^1}^2-\frac14\int|W|^4\). This is a continuous polynomial, so it is real-analytic. Its critical points are \(0\) and the bound states. For a bound state, multiplication of (BS) by \(\overline W\) and the Pohozaev identity give \(\|\nabla W\|^2=\|W\|^2=\frac12\int|W|^4\), so \(M(W)=2\mathcal E(W)\). It is therefore enough to show that \(\mathcal E\) takes only countably many values on the set \(\mathcal C\) of its critical points.

Let \(W_0\in\mathcal C\). The derivative of \(\nabla\mathcal E\) at \(W_0\) is \(L=I-K\), \(Kh=(1-\Delta)^{-1}(2|W_0|^2h+W_0^2\bar h)\). \(L\) is self-adjoint. \(K\) is compact: \(W_0\) is bounded and tends to \(0\) at infinity ([Caz], Theorem 8.1.1), so \(h_n\rightharpoonup0\) in \(H^1\) implies \(2|W_0|^2h_n+W_0^2\bar h_n\to0\) in \(L^2\). So \(\mathsf N=\ker L\) has finite dimension, and \(L\) is an isomorphism of \(\mathsf N^\perp\). Let \(P\) be the orthogonal projection on \(\mathsf N\). By the implicit function theorem for real-analytic maps there is a real-analytic map \(\eta\) from a neighbourhood of \(0\) in \(\mathsf N\) to \(\mathsf N^\perp\), \(\eta(0)=0\), such that near \((0,0)\) the solutions \((\xi,\zeta)\in\mathsf N\times\mathsf N^\perp\) of \((1-P)\nabla\mathcal E(W_0+\xi+\zeta)=0\) are exactly the pairs \((\xi,\eta(\xi))\). Put \(g(\xi)=\mathcal E(W_0+\xi+\eta(\xi))\). This is a real-analytic function of finitely many real variables, and \(\nabla g(\xi)=P\nabla\mathcal E(W_0+\xi+\eta(\xi))\), because \(\nabla\mathcal E(W_0+\xi+\eta(\xi))\in\mathsf N\) and the derivative of \(\eta\) has its values in \(\mathsf N^\perp\). Hence, if \(W=W_0+\xi+\zeta\in\mathcal C\) is close to \(W_0\), then \(\zeta=\eta(\xi)\), \(\nabla g(\xi)=0\) and \(\mathcal E(W)=g(\xi)\). By the Łojasiewicz inequality \(|g(\xi)-g(0)|^\theta\le C|\nabla g(\xi)|\) near \(0\), with some \(\theta\in(0,1)\) ([Ło]), \(g(\xi)=g(0)\). So \(\mathcal E(W)=\mathcal E(W_0)\) for all \(W\in\mathcal C\) in a neighbourhood of \(W_0\). (This statement is also a special case of the Łojasiewicz–Simon inequality of Feehan and Maridakis [FM], Theorem 1.)

As a subset of a separable metric space, \(\mathcal C\) is covered by countably many of these neighbourhoods. So \(\mathcal E\) takes only countably many values on \(\mathcal C\). ∎
~~~~


---

## C16. Stable blow-up: status of the Spectral Property; the examples must be expected to be unstable

**Kind:** gap in the presentation

**Sections:** §8 after Proposition 6; §9, "Not settled", item 4; §11, "Stability of these examples"

(a) The remark on the Spectral Property was out of date: it is proved for $`d=1`$ and has numerically assisted proofs for $`2\le d\le10`$; two recent preprints, not refereed, report that it is false for $`d\ge11`$. (b) "We have not studied their stability" is true but misleading, because the cited literature says that states of this kind are unstable. (c) Merle and Raphaël say that quantisation was conjectured "at least in the stable regime"; our examples say nothing about that regime.

**Place:** version 1, line 615; version 2, line 619.

OLD:

~~~~text
([MR], Theorem 2; for \(N=1\) without the unproved "Spectral Property")
~~~~

NEW:

~~~~text
([MR], Theorem 2; the "Spectral Property" which is assumed there in dimensions \(\ge2\) is proved for \(d=1\))
~~~~

**Place:** version 1, line 656; version 2, line 661.

OLD:

~~~~text
([MR], for \(N\ge2\) under the Spectral Property). The solutions used here are special solutions; we have not studied their stability.
~~~~

NEW:

~~~~text
([MR], Theorem 2; for \(d\ge2\) under the "Spectral Property"). The Spectral Property is proved for \(d=1\) and has numerically assisted proofs for \(d=2,3,4\) ([FMR], Theorem 2) and \(5\le d\le10\) ([YRZ], Theorem 1.1). Two preprints of December 2026, [Ano] and [Per], which are not refereed and which we did not check, claim proofs with ball or interval arithmetic for \(2\le d\le10\), and that the property is false for all \(d\ge11\). [MR], p. 5, say that quantisation was conjectured "at least in the stable regime"; our result says nothing against this. The solutions used here are special solutions and must be expected to be unstable, see Section 11. We have not studied their stability.
~~~~

**Place:** version 1, line 709; version 2, line 716.

OLD:

~~~~text
Within data \(e^{i\theta}A_0(r)\), \(d=2\), Simpson and Zwiers [SZ] prove (with a numerically assisted spectral property) that log–log blow-up with the profile \(W_1\) occurs for an open set of data of this class. So the mass \(M_1\) is concentrated in a stable way within this class. We do not use this.
~~~~

NEW:

~~~~text
Within data \(e^{i\theta}A_0(r)\), \(d=2\), Simpson and Zwiers ([SZ], Theorem 1.1) prove (with a numerically assisted spectral property) that log–log blow-up with the profile \(W_1\) occurs for an open set of data of this class. So the mass \(M_1\) is concentrated in a stable way within this class. (For \(m=2,3\) the spectral property is false in the form used there, [SZ], p. 6.) Without the symmetry the examples must be expected to be unstable. If \(u\) is the solution (2.1) with \(W=W_m\), then the data \((1-\varepsilon)u(t_0)\), \(0<\varepsilon<1\), give a global solution ([FG2], Corollary 22). "All excited states are conjectured to be unstable, regardless of any assumption on the nonlinearity" (Côte and Le Coz, arXiv:1007.3034v2, p. 2). The standing wave \(e^{it}W_m\) is linearly unstable for all large \(m\) ([Miz], Theorem 2); for \(m=1,2\) and for the first radial excited state unstable eigenvalues were computed by Pego and Warchall ([PW], Sections 5.4, 5.5). In the computations of Fibich and Gavish ([FG2], pp. 2713–2714) perturbed radial excited states blow up with the profile \(Q\), and \((1+\varepsilon)u(t_0)\), \(u\) as before, blows up with a ring profile. We do not use these results.
~~~~


---

## C17. Credits for vortex states

**Kind:** gap in the presentation

**Sections:** §11, "Vortex states"

Existence for $`d=3`$ is due to Benci and Visciglia (2003). Concentration on a circle for $`d=2`$ is due to Benci and D'Aprile (2002); Mizumachi proved error bounds. D'Aprile (2003) treats $`d=3`$, but not the critical power. What is reported about the paper of Lions is stated exactly. [BDV] and [BCN] use penalisation. The closest known statement to our note is [FG2], Theorem 24: every blow-up solution with data $`e^{im\theta}A_0(r)`$ concentrates at least the mass $`M_m`$ at $`0`$.

**Place:** version 2, line 714. (this text for version 2)

OLD:

~~~~text
We have not seen that paper; according to [CGNT], p. 31, he proves the existence of energy minimising solutions in each such class (the reports about the assumptions are not uniform).
~~~~

NEW:

~~~~text
We have not seen that paper. According to [CGNT], p. 31, he "proves the existence of energy minimizing solutions in each such class"; according to [IW], pp. 1–2, his results "are based on the hypothesis \(\sigma=0\)", that is, on the absence of the linear term in (BS). So we do not know whether his theorem covers (BS).
~~~~

**Place:** version 1, line 707. (this text for version 1)

OLD:

~~~~text
The ansatz \(e^{im\theta}R\) goes back to P.-L. Lions (1986; we have not seen the paper, see [CGNT], Section 1 and Section 4).
~~~~

NEW:

~~~~text
The ansatz \(e^{im\theta}R\) goes back to P.-L. Lions (1986). We have not seen that paper. According to [CGNT], p. 31, he "proves the existence of energy minimizing solutions in each such class"; according to [IW], pp. 1–2, his results "are based on the hypothesis \(\sigma=0\)", that is, on the absence of the linear term in (BS). So we do not know whether his theorem covers (BS).
~~~~

**Place:** version 2, line 714. (this text for version 2)

OLD:

~~~~text
For \(d=3\) existence of least-energy solutions of this form, for all \(m\), is contained in Theorem 1.1 of Clapp and Szulkin [CS] (with \(s=0\)). So the existence parts of Theorems 1, 2 and 9 are not claimed to be new.
~~~~

NEW:

~~~~text
For \(d=3\) existence of solutions \(e^{im\theta}u(\rho,z)\), \(u\ge0\), for all \(m\), is due to Benci and Visciglia ([BV], Theorem 2; all powers \(|W|^{q-2}W\), \(2<q<6\)). It is also contained in Theorem 1.1 of Clapp and Szulkin [CS] (with \(a=0\), \(b=\infty\), \(s=0\)); their solutions have least energy in their symmetry class ([CS], p. 4 and Proposition 2.6). So the existence parts of Theorems 1, 2 and 9 are not claimed to be new.
~~~~

**Place:** version 1, line 707. (this text for version 1)

OLD:

~~~~text
For \(d=3\) existence of least-energy solutions of this form, for all \(m\), is contained in Theorem 1.1 of Clapp and Szulkin [CS] (with \(s=0\)). So the existence parts of Theorems 1 and 2 are not new.
~~~~

NEW:

~~~~text
For \(d=3\) existence of solutions \(e^{im\theta}u(\rho,z)\), \(u\ge0\), for all \(m\), is due to Benci and Visciglia ([BV], Theorem 2; all powers \(|W|^{q-2}W\), \(2<q<6\)). It is also contained in Theorem 1.1 of Clapp and Szulkin [CS] (with \(a=0\), \(b=\infty\), \(s=0\)); their solutions have least energy in their symmetry class ([CS], p. 4 and Proposition 2.6). So the existence parts of Theorems 1 and 2 are not claimed to be new.
~~~~

**Place:** version 1, line 707; version 2, line 714.

OLD:

~~~~text
For \(d=2\) the concentration on the circle \(r=\sqrt2\,m\) is due to Mizumachi [Miz], Theorem 1, after a formal analysis of Pego and Warchall [PW]; his error bounds imply \(M_m=8\sqrt3\,\pi m+O(1)\), which is not enough for Lemma 3.1.
~~~~

NEW:

~~~~text
For \(d=2\) the concentration on the circle \(r=\sqrt2\,m\) was found formally by Pego and Warchall ([PW], Appendix A.1). In the semiclassical form (radial potentials, powers \(|W|^{q-2}W\) with \(2<q<6\)) concentration on a circle is due to Benci and D'Aprile [BD]; we know this paper only from its review and from [DA] and [Miz], p. 2. Mizumachi ([Miz], Theorem 1) proved the convergence to the one-dimensional soliton with error bounds. They imply \(M_m=8\sqrt3\,\pi m+O(1)\), which is not enough for Lemma 3.1.
~~~~

**Place:** version 2, line 714. (this text for version 2)

OLD:

~~~~text
can blow up ([FG2], Theorem 10), who noted that the explicit solution (2.1) with \(W=W_m\) has the mass \(M_m\) ([FG2], Remark 14; also [SZ], p. 5), and who computed the ratios \(4.12,\ 7.65,\ 11.3,\ 15.0,\ 18.7,\ 22.4\), \(m=1,\dots,6\) ([FG], Table I). For \(m=1\) a trial function gives \(M_1\le16\pi\) (this is in substance in [FG2], p. 2710), which is better than the upper bound of Theorem 2.
~~~~

NEW:

~~~~text
can blow up ([FG2], Theorem 10), who noted that the explicit solution (2.1) with \(W=W_m\) is a singular solution with exactly the mass \(M_m\) ([FG2], (22) and Remark 14; also [SZ], p. 5), who proved that every blow-up solution with data \(e^{im\theta}A_0(r)\) in \(H^1\) concentrates at least the mass \(M_m\) at \(0\) ([FG2], Theorem 24), and who computed the ratios \(4.12,\ 7.65,\ 11.3,\ 15.0,\ 18.7,\ 22.4\), \(m=1,\dots,6\) ([FG], Table I; numerical values without error bounds; for \(m=2\) the certified value is \(7.6705\ldots\)). For \(m=1\) the trial function \(re^{-r^2}\) in the definition of \(\Lambda(1)\) gives \(M_1\le16\pi=50.26\ldots\), which is better than the upper bound \(12\sqrt3\,\pi=65.29\ldots\) of Theorem 2. (This is the case \(m=1\) of an estimate of Kruglov and Logvin, see [FG2], (50), (51), p. 2710.)
~~~~

**Place:** version 1, line 707. (this text for version 1)

OLD:

~~~~text
can blow up ([FG2], Theorem 10), and who computed the ratios \(4.12,\ 7.65,\ 11.3,\ 15.0,\ 18.7,\ 22.4\), \(m=1,\dots,6\) ([FG], Table I).
~~~~

NEW:

~~~~text
can blow up ([FG2], Theorem 10), who noted that the explicit solution (2.1) with \(W=W_m\) is a singular solution with exactly the mass \(M_m\) ([FG2], (22) and Remark 14), who proved that every blow-up solution with data \(e^{im\theta}A_0(r)\) in \(H^1\) concentrates at least the mass \(M_m\) at \(0\) ([FG2], Theorem 24), and who computed the ratios \(4.12,\ 7.65,\ 11.3,\ 15.0,\ 18.7,\ 22.4\), \(m=1,\dots,6\) ([FG], Table I; numerical values without error bounds; for \(m=2\) the certified value is \(7.6705\ldots\)).
~~~~

**Place:** version 1, line 707; version 2, line 714.

OLD:

~~~~text
For \(d\ge3\) we did not find the concentration statement for the autonomous equation, but the function \(\tau(1+\tau^{-2})^{3/2}\) and the reduction method are the usual ones: compare Ambrosetti–Malchiodi–Ni [AMN], Bonheure–Di Cosmo–Van Schaftingen [BDV], Bonheure–Cingolani–Nys [BCN].
~~~~

NEW:

~~~~text
For \(d\ge3\) we did not find the concentration statement for the autonomous equation. (D'Aprile [DA] proves concentration on a circle for \(d=3\), but only for \(2<q<1+\sqrt5\), which excludes \(q=\frac{10}3\), and for potentials which are not constant in \(z\).) But the function \(\tau(1+\tau^{-2})^{3/2}\) is the auxiliary function of Ambrosetti, Malchiodi and Ni [AMN] (spheres of codimension one) and of Bonheure, Di Cosmo and Van Schaftingen [BDV] (spheres of any dimension; see also Bonheure, Cingolani and Nys [BCN] for circles), and the reduction method is that of [AMN]; [BDV] and [BCN] use a penalisation method.
~~~~


---

## C18. Section 2 and "larger masses": the textbook source

**Kind:** gap in the presentation

**Sections:** §0, last paragraph; §2, first sentence; §11, "Excited states give larger concentrated masses"

Proposition 2.1 for every bound state, with the remark on excited states, is in Cazenave's book ([Caz], Remark 6.7.3).

**Place:** version 1, line 15; version 2, line 17.

OLD:

~~~~text
is due to Merle (1990) and is stated explicitly by Merle and Raphaël (2005).
~~~~

NEW:

~~~~text
is due to Merle (1990); it is also in Cazenave's book ([Caz], Remark 6.7.3) and is stated explicitly by Merle and Raphaël (2005).
~~~~

**Place:** version 1, line 87; version 2, line 89.

OLD:

~~~~text
This section is well known (Weinstein, Cazenave–Weissler, Merle); we give the computation.
~~~~

NEW:

~~~~text
This section is well known (Weinstein, Cazenave–Weissler, Merle): see [Mer], pp. 224–225, for every stationary solution, and [Caz], Remark 6.7.3, for excited states and the limit \(M(W)\delta_0\). We give the computation.
~~~~

**Place:** version 1, line 703; version 2, line 710.

OLD:

~~~~text
This is due to Merle [Mer]. Merle and Raphaël [MR] write
~~~~

NEW:

~~~~text
This is due to Merle [Mer]. It is also in Cazenave's book: for the solution (2.1) "the loss of \(L^2\) norm at blowup is equal to \(\|R\|_{L^2}\) if \(\psi\) is a ground state of (6.6.3), but it is larger if \(\psi\) is an excited state" ([Caz], Remark 6.7.3, p. 197). Merle and Raphaël [MR] write
~~~~


---

## C19. Two sentences about Theorem 11

**Kind:** gap in the presentation (only version 2)

**Sections:** v2, §9, "Settled", item 4

(a) "Each of these masses" referred to total masses at several points or to all of $`ℳ_2`$; Theorem 11 is about $`M(W)`$ for bound states $`W`$ and one point. (b) [SZ], Theorem 1.1, contains a statement on blow-up with a residual for the vortex state $`W_1`$ in the log–log regime.

**Place:** version 2, line 654. (only version 2)

OLD:

~~~~text
4. For \(d=2\) each of these masses is also concentrated by an infinite-dimensional family of solutions which leave a non-trivial regular part \(z^*\) (Theorem 11).
~~~~

NEW:

~~~~text
4. For \(d=2\) the mass \(M(W)\) of every bound state \(W\), in particular each mass mentioned in items 1 and 2, is also concentrated at one point by an infinite-dimensional family of solutions which leave a non-trivial regular part \(z^*\) (Theorem 11).
~~~~

**Place:** version 2, line 718. (only version 2)

OLD:

~~~~text
For other bound states we did not find such a statement.
~~~~

NEW:

~~~~text
For the vortex state \(W_1\), \(d=2\), there is a result of another kind: for an open set of data \(e^{i\theta}A_0(r)\) with \(M_1<\|u_0\|^2<M_1+\alpha\), Simpson and Zwiers ([SZ], Theorem 1.1, (1.12)) obtain log–log blow-up such that \(u(t)\) minus the rescaled profile converges in \(L^2\) to a function \(u^*\); so \(\|u^*\|^2=\|u_0\|^2-M_1>0\) (with a numerically assisted spectral property; \(u^*\) is not prescribed). For a prescribed regular part \(z^*\) and a bound state different from \(Q\) we did not find such a statement.
~~~~


---

## C20. Title and summary

**Kind:** minor

**Sections:** title; §0

"Not quantised in any dimension" can be misread. The programs *prove* the enclosures; the two programs of one part differ in the arithmetic and in the error bounds, and independent programs of a referee confirm them. Uniqueness of the radial states is not claimed.

**Place:** version 1, line 1; version 2, line 1.

OLD:

~~~~text
# P133. Concentrated mass at blow-up for the L²-critical NLS: not quantised in units of ‖Q‖² in any dimension d ≥ 2
~~~~

NEW:

~~~~text
# Concentrated mass at blow-up for the L²-critical NLS is not always an integer multiple of ‖Q‖² (every dimension d ≥ 2)
~~~~

**Place:** version 1, line 11; version 2, line 11.

OLD:

~~~~text
each part checked by two independent programs
~~~~

NEW:

~~~~text
each part proved by two programs with different arithmetic and different error estimates; an independently written program confirms each part
~~~~

**Place:** version 1, line 11; version 2, line 11.

OLD:

~~~~text
For \(d=2\): real radial bound states with 1, 2, 3 zeros have masses
~~~~

NEW:

~~~~text
For \(d=2\): there are real radial bound states with exactly 1, 2, 3 zeros and with the masses
~~~~

**Place:** version 1, line 11; version 2, line 11.

OLD:

~~~~text
and vortex states with \(m=1,2,3,4\) have masses
~~~~

NEW:

~~~~text
and vortex states with \(m=1,2,3,4\) and with the masses
~~~~

**Place:** version 1, line 11; version 2, line 11.

OLD:

~~~~text
For \(d=3\) and \(d=4\): real radial bound states with 1, 2 zeros have masses
~~~~

NEW:

~~~~text
For \(d=3\) and \(d=4\): there are real radial bound states with exactly 1, 2 zeros and with the masses
~~~~


---

## C21. "Concentrated mass" is defined; two vague sentences

**Kind:** minor

**Sections:** §0, bullets on Corollaries 4 and 5; §1.1, after the definition of 𝓜_d


**Place:** version 1, line 12; version 2, line 12.

OLD:

~~~~text
and "almost every" \(m\) the explicit pseudo-conformal solution
~~~~

NEW:

~~~~text
and all \(m\) outside a set of density zero the explicit pseudo-conformal solution
~~~~

**Place:** version 1, line 13; version 2, line 15.

OLD:

~~~~text
concentrated at finitely many points are asymptotically dense in \([0,\infty)\).
~~~~

NEW:

~~~~text
concentrated at finitely many points have no gaps of fixed size near infinity: for every \(\eta>0\), every interval of length \(\eta\) which lies far enough to the right contains the mass of a solution all of whose mass is concentrated at finitely many points.
~~~~

**Place:** version 1, line 32; version 2, line 34.

OLD:

~~~~text
So \(\mathcal M_d\) contains only masses which are concentrated *at one point*, by *Schwartz* data, with *no* residual mass.
~~~~

NEW:

~~~~text
So \(\mathcal M_d\) contains only masses which are concentrated *at one point*, by *Schwartz* data, with *no* residual mass. For general solutions we use the following words. A solution \(u\) which blows up at time \(T\) *concentrates the mass* \(M>0\) *at* \(x_0\) if \(|u(t)|^2dx\rightharpoonup M\delta_{x_0}+\nu\) as \(t\to T\), with a finite measure \(\nu\) such that \(\nu(\{x_0\})=0\).
~~~~


---

## C22. Reference for the uniqueness of Q

**Kind:** minor

**Sections:** §1.1


**Place:** version 1, line 28; version 2, line 30.

OLD:

~~~~text
\(Q\) is the ground state, the unique positive radial solution of (BS).
~~~~

NEW:

~~~~text
\(Q\) is the ground state, the unique positive radial solution of (BS) (uniqueness: Kwong [Kw]).
~~~~


---

## C23. Remark 3.2 for m = 2 and m = 4

**Kind:** minor (addition)

**Sections:** §3, Remark 3.2, last sentence

For a bound state $`e^{im\theta}f(r)`$ the quotient in the definition of $`\Lambda(m^2)`$ is $`\frac12M`$. So $`M_m`$ is the smallest mass of such a state, and Theorem 3(b) gives an upper bound for $`M_2`$ and $`M_4`$.

**Place:** version 1, line 120; version 2, line 122.

OLD:

~~~~text
So for the other \(m\le100\) one needs a computer only for the value of \(\|Q\|^2\).
~~~~

NEW:

~~~~text
So for the other \(m\le100\) one needs a computer only for the value of \(\|Q\|^2\). For \(m=2\) and \(m=4\) one can use Theorem 3(b) in addition: by the definition of \(\Lambda(m^2)\) and (4.4), \(M_m\) is the smallest mass of a bound state of the form \(e^{im\theta}f(r)\), \(f\) real, so \(M_m\le M(W^{[m]})\) and \(7.44<M_2/\|Q\|^2<7.68\), \(14.88<M_4/\|Q\|^2<14.9993\).
~~~~


---

## C24. Several bubbles at one point

**Kind:** minor

**Sections:** §8, after Proposition 6; §9, "Not settled", item 6; §11, last paragraph

[MaR], p. 5, claims the result in every dimension.

**Place:** version 1, line 615; version 2, line 619.

OLD:

~~~~text
and with Merle's theorem \(k\|Q\|^2\) at \(k\) points.
~~~~

NEW:

~~~~text
and with Merle's theorem \(k\|Q\|^2\) at \(k\) points. (Masses \(K\|Q\|^2\) at a *single* point are known for \(d=2\) [MaR]; the authors say on p. 5, without details, that this holds "in any space dimension with same proof".)
~~~~

**Place:** version 1, line 658; version 2, line 663.

OLD:

~~~~text
\(K\|Q\|^2\) at one point is a theorem of Martel and Raphaël [MaR].)
~~~~

NEW:

~~~~text
\(K\|Q\|^2\) at one point is a theorem of Martel and Raphaël [MaR]; for other dimensions see the remark after Proposition 6.)
~~~~


---

## C25. Proposition 7: the hypothesis

**Kind:** minor

**Sections:** §8, Proposition 7 and the paragraph after its proof


**Place:** version 1, line 627; version 2, line 631.

OLD:

~~~~text
In particular every concentrated mass is a finite sum of masses of bound states, and for \(d=1\) it is an integer multiple of \(\|Q\|^2\).*
~~~~

NEW:

~~~~text
In particular every concentrated mass is a finite sum of masses of bound states, and for \(d=1\) it is an integer multiple of \(\|Q\|^2\).*

(The hypothesis is a weak form of soliton resolution: \(v\) is asymptotically a finite sum of modulated bound states plus a free wave. The convergence of \(\lambda_j(s)/s\) and \(y_j(s)/s\) is an additional assumption, but it is not essential. Without it one passes to subsequences: each atom of each weak limit point of \(|u(t)|^2dx\), \(t\uparrow0\), is still a finite sum of masses \(M(W_j)\), because a bubble for which \(\lambda_j(s)/s\) does not tend to \(0\) along the subsequence gives no atom.)
~~~~

**Place:** version 1, line 631; version 2, line 635.

OLD:

~~~~text
(for example a breather)
~~~~

NEW:

~~~~text
(for example a breather, i.e. a localised solution which is periodic in time up to symmetries but is not a standing wave)
~~~~


---

## C26. The refined question is in the literature

**Kind:** minor

**Sections:** §8, "Refined question"

Colliander lists it for $`d=2`$ as an open question.

**Place:** version 1, line 633; version 2, line 637.

OLD:

~~~~text
This is how the word is used in Raphaël's lecture notes and in Colliander's talk (Section 11). By Proposition 7 it would follow from soliton resolution. Our results are consistent with it and do not decide it. The next remark shows that it is a real restriction, at least for \(d=2\).
~~~~

NEW:

~~~~text
This question is not ours: Colliander lists it (for \(d=2\)) under "Conjectures/Open Questions" ([Col], p. 5); see Section 11 for other uses of the word "quantized". For data in \(\Sigma\) a positive answer would follow from soliton resolution in the form assumed in Proposition 7. Our results are consistent with a positive answer and do not decide the question. Proposition 8 shows that it is a real restriction, at least for \(d=2\).
~~~~


---

## C27. Last paragraph of Section 8

**Kind:** minor

**Sections:** §8, after the proof of Proposition 8


**Place:** version 1, line 639; version 2, line 643.

OLD:

~~~~text
So for \(d=2\) explicit solutions of the form (2.1), and Merle's solutions built on bound states, give only countably many masses. We do not know a solution whose concentrated mass is outside this countable set (closed under finite sums), and we do not know whether the masses form a continuum in any dimension.
~~~~

NEW:

~~~~text
So for \(d=2\) the solutions (2.1), and Merle's solutions built on bound states, concentrate at a single point only countably many different masses. We do not know any solution which concentrates at one point a mass that is not a finite sum of masses of bound states, and we do not know whether \(\mathcal M_d\) contains an interval for some \(d\).
~~~~


---

## C28. Section 9: two additions

**Kind:** minor

**Sections:** §9, "Settled", item 2; "Not settled", item 3


**Place:** version 1, line 648; version 2, line 652.

OLD:

~~~~text
for \(d=3,4\) the data are of class \(C^2\) and not Schwartz functions)
~~~~

NEW:

~~~~text
for \(d=3,4\) the data are of class \(C^2\) and not Schwartz functions, because \(|W|^{4/d}W\) is not smooth where \(W\) changes sign)
~~~~

**Place:** version 1, line 655; version 2, line 660.

OLD:

~~~~text
which we did not check; that paper says itself that its mass condition
~~~~

NEW:

~~~~text
which we did not check; according to [Zh], p. 4, the case of radial solutions, \(d\ge2\), follows from results of Kwak and Kwon, arXiv:2602.21968v2. [Zh] says itself that its mass condition
~~~~


---

## C29. Section 10.1: the two meanings of "finite codimensional stability"

**Kind:** minor

**Sections:** §10.1


**Place:** version 1, line 670; version 2, line 677.

OLD:

~~~~text
Two different statements are called "finite codimensional stability" in the literature:
~~~~

NEW:

~~~~text
Two different statements must be distinguished. (The words "finite codimensional stability" are also used for the first one: Krieger, Lenzmann and Raphaël, arXiv:0808.2324v1, p. 4, use them for the theorem of [BW]; similarly [Ra], p. 14.)
~~~~

**Place:** version 1, line 675; version 2, line 682.

OLD:

~~~~text
We read the sentence of Bourgain and Wang as (I).
~~~~

NEW:

~~~~text
We read the sentence of Bourgain and Wang as (I), because a statement of type (F) is their own Theorem 1′.
~~~~


---

## C30. Section 10.2: hypotheses in the table

**Kind:** minor

**Sections:** §10.2


**Place:** version 1, line 681; version 2, line 688.

OLD:

~~~~text
(F) for \(\phi\) in \(P_{A_1}=\{\phi\in H^{A_1}:\langle x\rangle^{A_1}\phi\in L^2,\ D^\alpha\phi(0)=0\ \text{for}\ |\alpha|<A_1-[d/2]\}\), with an error \(O(|t|^A)\) in \(X_A\), \(A<A_1\). The dependence on \(\phi\) is Lipschitz from \(X_{A_1}\) to \(X_A\) ((3.47), p. 209). Because of the loss \(A_1>A\) this does not give a manifold in one fixed space of initial data
~~~~

NEW:

~~~~text
(F). Let \(X_A=\{\phi\in H^A:\langle x\rangle^A\phi\in L^2\}\) and \(P_A=\{\phi\in X_A:D^\alpha\phi(0)=0\ \text{for}\ |\alpha|<A-[d/2]\}\). Given \(A\) there is \(A_1\) such that for each \(\phi\in P_{A_1}\) there is a solution on some interval \([-\delta,0)\) with an error \(O(|t|^A)\) in \(X_A\). The dependence on \(\phi\) is Lipschitz from \(X_{A_1}\) to \(X_A\) ((3.47), p. 209). Because of this loss of regularity the theorem does not give a manifold in one fixed space of initial data
~~~~

**Place:** version 1, line 683; version 2, line 690.

OLD:

~~~~text
(The log–log side uses results which need the Merle–Raphaël spectral property, see [MMRS], Section 2.)
~~~~

NEW:

~~~~text
(The log–log side uses results which need the Merle–Raphaël spectral property; for \(d=2\) it has a numerically assisted proof [FMR].)
~~~~

**Place:** version 1, line 684; version 2, line 691.

OLD:

~~~~text
| Röckner–Su–Zhang [RSZ1], Theorem 1.4 | 1, 2 | (F) at \(K\) points, with fewer conditions, and uniqueness in a class of solutions with a rate of convergence |
~~~~

NEW:

~~~~text
| Röckner–Su–Zhang [RSZ1], [RSZ], Theorem 1.4 (2021/2024) | 1, 2 | (F) at \(K\) points, for profiles which are small in \(H^{2m+2+d}\) and vanish at each point to order \(2m\) (\(m\ge4\) for \(d=1\), \(m\ge3\) for \(d=2\)). Either the points are arbitrary and the frequencies almost equal, or the frequencies are arbitrary and the points far apart. For \(m\ge10\) uniqueness in a class of solutions with a rate of convergence |
~~~~

**Place:** version 1, line 685; version 2, line 692.

OLD:

~~~~text
A solution with \(u(t)-S(t)\to r^*\) and
~~~~

NEW:

~~~~text
A solution with \(u(t)-\widetilde R(t)\to r^*\) in \(L^2\) and
~~~~


---

## C31. Section 10.3: two attributions

**Kind:** minor

**Sections:** §10.3, items 1 and 3


**Place:** version 1, line 691; version 2, line 698.

OLD:

~~~~text
form a codimension 1 manifold?" We found no later answer.
~~~~

NEW:

~~~~text
form a codimension 1 manifold?" and adds: "This is clearly suggested by" [MRS] and [KS]. (According to [KS], p. 4, the conjecture is also in Bourgain's book *Global solutions of nonlinear Schrödinger equations*, AMS Colloquium Publications 46 (1999), "although in less precise form"; we have not seen this book.) We found no later answer.
~~~~

**Place:** version 1, line 693; version 2, line 700.

OLD:

~~~~text
The obstacle named by all authors is the low regularity of the nonlinearity.
~~~~

NEW:

~~~~text
The obstacle named in [BW] (p. 199) and in [MRS] (p. 6) is the low regularity of the nonlinearity.
~~~~


---

## C32. Limits of the search of the literature

**Kind:** minor

**Sections:** §11, first paragraph


**Place:** version 1, line 701; version 2, line 708.

OLD:

~~~~text
zbMATH, HAL, Crossref, authors' pages).
~~~~

NEW:

~~~~text
zbMATH, HAL, Crossref, authors' pages). Google Scholar and MathSciNet were not searched, there was no full-text search, and in the listings we read only titles and authors.
~~~~


---

## C33. The word "quantised" in the literature

**Kind:** minor

**Sections:** §11, "Excited states …", last three sentences

The sources use the word with different meanings.

**Place:** version 1, line 703; version 2, line 710.

OLD:

~~~~text
In Raphaël's lecture notes [Ra] (pp. 11–12) the mass \(|Q_i|_{L^2}\) is called "quantized but arbitrarily large", and in a talk of Colliander [Col] (p. 5) "Concentrated mass amounts are quantized" is explained by "ground and excited state profiles". So "quantised" is often meant in the sense of the refined question of Section 8.
~~~~

NEW:

~~~~text
In Raphaël's lecture notes [Ra] (pp. 11–12) the mass \(|Q_i|_{L^2}\) of an excited state is called "quantized but arbitrarily large"; on p. 12 the conjecture is introduced with the words that a blow-up solution "focuses a quantized and universal amount of mass at a finite number of points", but its exact statement asks only for \(m_i\in[\int Q^2,+\infty)\). Martel and Raphaël ([MaR], p. 3, \(d=2\)) write that "it is conjectured (see e.g. [42]) that any finite time blow up solution concentrates at the blow up time universal quanta of mass \(m_j>0\) at a finite number of points" ([42] is [MR]); they give no formula for the quanta. In the notes of a talk of Colliander ([Col], p. 5) an item of the list "Conjectures/Open Questions" reads: "Concentrated mass amounts are quantized: The explicit blowups constructed by pseudoconformally transforming time periodic solutions with ground and excited state profiles are the only asymptotic profiles." So the word "quantised" is used with different meanings; in [Col] it has the sense of the refined question of Section 8.
~~~~


---

## C34. Section 6: four small corrections

**Kind:** minor

**Sections:** §6, introduction; §6.1; Lemma 6.2; §6.3

(The fifth one is C13.) Lemma 6.2, last statement, needs $`\beta\ne0`$. For $`d=3,4`$ the estimate which replaces (6.2) is stated, and the step of the proof that changes is given.

**Place:** version 1, line 527; version 2, line 531.

OLD:

~~~~text
The programs, the data and three detailed texts with all lemmas
~~~~

NEW:

~~~~text
The programs, the data and four detailed texts with all lemmas
~~~~

**Place:** version 1, line 575; version 2, line 579.

OLD:

~~~~text
with the bounds stated in Theorem 3. The solution without zeros is positive
~~~~

NEW:

~~~~text
The enclosures printed by the programs imply the bounds for \(\|Q\|^2\) and for the three quotients in Theorem 3(a). The solution without zeros is positive
~~~~

**Place:** version 1, line 553; version 2, line 557.

OLD:

~~~~text
If \(qh^2<\frac12\), \(u_\beta\) has no zero in \([0,h]\).*
~~~~

NEW:

~~~~text
If \(\beta\ne0\) and \(qh^2<\frac12\), \(u_\beta\) has no zero in \([0,h]\).*
~~~~

**Place:** version 1, line 587; version 2, line 591.

OLD:

~~~~text
and an obvious change of (6.2) (`CERT_d34.md`, Lemma 2).
~~~~

NEW:

~~~~text
and with \(0<\int_{r_1}^\infty u^2r^{d-1}dr\le u(r_1)^2\sum_{j=0}^{d-1}\binom{d-1}j\,j!\,r_1^{d-1-j}(2\kappa)^{-j-1}\) instead of (6.2) (`CERT_d34.md`, Lemma 2). One step of the proof changes: for \(\beta\in\mathcal D\) the function \(r^{d-1}w'\) increases to a limit \(\le0\), so \(w'\to0\); \(w\) decreases to a limit \(l\in[0,1)\), and \(l>0\) would give \((r^{d-1}w')'\ge\mu r^{d-1}\) with \(\mu>0\), which is impossible.
~~~~


---

## C35. Reference list

**Kind:** minor

**Sections:** References

New entries for the texts cited above; exact notes on what was read. ("M18.13" and "M18.14" concern version 2 only, "M18.15" version 1 only.)

**Place:** version 1, line 735; version 2, line 987.

OLD:

~~~~text
* [BCN] D. Bonheure,
~~~~

NEW:

~~~~text
* [Ano] Anonymous, *The Merle–Raphaël spectral property for mass-critical NLS holds exactly in dimensions d ≤ 10*, preprint, version 0.1.0-candidate (23 December 2026), doi:10.5281/zenodo.25575538. Not refereed; only the summary of the results read.
* [BCN] D. Bonheure,
~~~~

**Place:** version 1, line 756; version 2, line 1011.

OLD:

~~~~text
* [PW] R. L. Pego,
~~~~

NEW:

~~~~text
* [Per] M. Perreault, *The radial Merle–Raphaël Spectral Property holds exactly up to dimension 12*, preprint, version 1.0.1 (25 December 2026), doi:10.5281/zenodo.25619369. Not refereed; abstract and introduction read.
* [PW] R. L. Pego,
~~~~

**Place:** version 1, line 739; version 2, line 991.

OLD:

~~~~text
author's version, PDF of 28 Dec 2024. Read: Theorems 8.1.1, 8.1.6.
~~~~

NEW:

~~~~text
author's version, PDF of 28 Dec 2024. Read: Remark 6.7.3, Theorems 8.1.1, 8.1.6.
~~~~

**Place:** version 1, line 740; version 2, line 992.

OLD:

~~~~text
Read: Section 1, Lemma 2.1.
~~~~

NEW:

~~~~text
Read: Section 1, Lemma 2.1, Section 4 (pp. 31–32).
~~~~

**Place:** version 2, line 994. (this text for version 2)

OLD:

~~~~text
* [CS] M. Clapp, A. Szulkin, *Multiple solutions to a nonlinear Schrödinger equation with Aharonov–Bohm magnetic potential*, NoDEA 17 (2010), 229–248. Author's copy; introduction and statement of Theorem 1.1 read.
~~~~

NEW:

~~~~text
* [CS] M. Clapp, A. Szulkin, *Multiple solutions to a nonlinear Schrödinger equation with Aharonov–Bohm magnetic potential*, NoDEA 17 (2010), 229–248. Author's copy; read: introduction, Theorem 1.1, Proposition 2.6.
~~~~

**Place:** version 1, line 742. (this text for version 1)

OLD:

~~~~text
* [CS] M. Clapp, A. Szulkin, NoDEA 17 (2010), 229–248 (magnetic Schrödinger equation with an Aharonov–Bohm potential). Author's copy; statement of Theorem 1.1 read.
~~~~

NEW:

~~~~text
* [CS] M. Clapp, A. Szulkin, *Multiple solutions to a nonlinear Schrödinger equation with Aharonov–Bohm magnetic potential*, NoDEA 17 (2010), 229–248. Author's copy; read: introduction, Theorem 1.1, Proposition 2.6.
* [CSZ] D. Cao, Y. Su, D. Zhang, *Construction of multi-bubble blow-up solutions to the L²-critical half-wave equation*, arXiv:2207.13437v2 (19 Sept 2023); J. London Math. Soc. 110 (2024), no. 3, e12974. Introduction read (arXiv version).
* [DA] T. D'Aprile, *On a class of solutions with non-vanishing angular momentum for nonlinear Schrödinger equations*, Differential Integral Equations 16 (2003), 349–384. Read: introduction and Theorem 5.1 (text returned by a search tool).
~~~~

**Place:** version 1, line 736; version 2, line 988.

OLD:

~~~~text
* [BDV] D. Bonheure,
~~~~

NEW:

~~~~text
* [BD] V. Benci, T. D'Aprile, *The semiclassical limit of the nonlinear Schrödinger equation in a radial potential*, J. Differential Equations 184 (2002), 109–138. Not read; cited after the review MR1929149, [DA] and [Miz].
* [BDV] D. Bonheure,
~~~~

**Place:** version 1, line 738; version 2, line 990.

OLD:

~~~~text
* [BW] J. Bourgain,
~~~~

NEW:

~~~~text
* [BV] V. Benci, N. Visciglia, *Solitary waves with non-vanishing angular momentum*, Adv. Nonlinear Stud. 3 (2003), 151–160. Read: Section 1 and the statements of Theorems 1–3 (text returned by a search tool).
* [BW] J. Bourgain,
~~~~

**Place:** version 1, line 745; version 2, line 998.

OLD:

~~~~text
* [IW] J. Iaia,
~~~~

NEW:

~~~~text
* [FGW] G. Fibich, N. Gavish, X.-P. Wang, *New singular solutions of the nonlinear Schrödinger equation*, Physica D 211 (2005), 193–220. Author's copy; the quoted statement read.
* [FM] P. M. N. Feehan, M. Maridakis, *Łojasiewicz–Simon gradient inequalities for analytic and Morse–Bott functions on Banach spaces*, arXiv:1510.03817v10; J. reine angew. Math. 765 (2020), 35–67. Statement of Theorem 1 read.
* [FMR] G. Fibich, F. Merle, P. Raphaël, *Proof of a spectral property related to the singularity formation for the \(L^2\) critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13. Abstract and introduction read.
* [IW] J. Iaia,
~~~~

**Place:** version 2, line 1001. (this text for version 2)

OLD:

~~~~text
* [LZ] Z. Lin,
~~~~

NEW:

~~~~text
* [Kw] M. K. Kwong, *Uniqueness of positive solutions of \(\Delta u-u+u^p=0\) in \(\mathbb R^n\)*, Arch. Rational Mech. Anal. 105 (1989), 243–266. Not read; cited after [Caz] and [CGNT].
* [Ło] S. Łojasiewicz, *Ensembles semi-analytiques*, preprint, IHES, Bures-sur-Yvette, 1965. Not read; cited after [FM].
* [LZ] Z. Lin,
~~~~

**Place:** version 1, line 748. (this text for version 1)

OLD:

~~~~text
* [MaR] Y. Martel,
~~~~

NEW:

~~~~text
* [Kw] M. K. Kwong, *Uniqueness of positive solutions of \(\Delta u-u+u^p=0\) in \(\mathbb R^n\)*, Arch. Rational Mech. Anal. 105 (1989), 243–266. Not read; cited after [Caz] and [CGNT].
* [Ło] S. Łojasiewicz, *Ensembles semi-analytiques*, preprint, IHES, Bures-sur-Yvette, 1965. Not read; cited after [FM].
* [MaR] Y. Martel,
~~~~

**Place:** version 1, line 750; version 2, line 1004.

OLD:

~~~~text
Read: statement of Theorem 1 and the introduction (arXiv version).
~~~~

NEW:

~~~~text
Read: introduction with Theorems 1 and 2 (arXiv version).
~~~~

**Place:** version 1, line 756; version 2, line 1011.

OLD:

~~~~text
Appendix A read.
~~~~

NEW:

~~~~text
Read: Sections 5.4, 5.5, Appendix A.
~~~~

**Place:** version 1, line 760; version 2, line 1015.

OLD:

~~~~text
* [Zh] L. Zhang,
~~~~

NEW:

~~~~text
* [YRZ] K. Yang, S. Roudenko, Y. Zhao, *Blow-up dynamics and spectral property in the \(L^2\)-critical nonlinear Schrödinger equation in high dimensions*, arXiv:1712.07647; Nonlinearity 31 (2018), 4354–4392. Abstract and introduction read.
* [Zh] L. Zhang,
~~~~

**Place:** version 2, line 996. (only version 2)

OLD:

~~~~text
* [FG] G. Fibich,
~~~~

NEW:

~~~~text
* [DA] T. D'Aprile, *On a class of solutions with non-vanishing angular momentum for nonlinear Schrödinger equations*, Differential Integral Equations 16 (2003), 349–384. Read: introduction and Theorem 5.1 (text returned by a search tool).
* [FG] G. Fibich,
~~~~

**Place:** version 2, line 1019. (only version 2)

OLD:

~~~~text
V. Benci, T. D'Aprile, J. Differential Equations 184 (2002), 109–138, and V. Benci, N. Visciglia, Adv. Nonlinear Stud. 3 (2003), 151–160 (semiclassical states with angular momentum, which may contain part of the existence and concentration statements for \(d=2,3\)); the published versions of [MR], [MRS].
~~~~

NEW:

~~~~text
the published versions of [MR], [MRS]; J. Bourgain, *Global solutions of nonlinear Schrödinger equations*, AMS Colloquium Publications 46 (1999).
~~~~

**Place:** version 1, line 762. (only version 1)

OLD:

~~~~text
G. Fibich, *The nonlinear Schrödinger equation* (Springer, 2015); the published versions of [MR], [MRS].
~~~~

NEW:

~~~~text
G. Fibich, *The nonlinear Schrödinger equation* (Springer, 2015); J. Bourgain, *Global solutions of nonlinear Schrödinger equations*, AMS Colloquium Publications 46 (1999); the published versions of [MR], [MRS].
~~~~


---

## C36. "Stronger statement" for d ≥ 4

**Kind:** minor (only version 2)

**Sections:** v2, §1.3, last paragraph

Density modulo every $`q`$ contains Corollary 5, but not Corollary 4(b).

**Place:** version 2, line 83. (only version 2)

OLD:

~~~~text
For \(d\ge4\) there is a stronger statement: \(\mathcal M_d\) is dense modulo every \(q>0\) (Theorem 9 and Corollary 10, Appendix A).
~~~~

NEW:

~~~~text
For \(d\ge4\) there is a further statement: \(\mathcal M_d\) is dense modulo every \(q>0\) (Theorem 9 and Corollary 10, Appendix A). (With \(q=\|Q\|^2\) and Merle's theorem this contains Corollary 5 for \(d\ge4\). It does not contain Corollary 4(b): the set \(\mathbb Z\cup\sqrt2\,\mathbb Z\) is dense modulo every \(q>0\).)
~~~~

**Place:** version 2, line 651. (only version 2)

OLD:

~~~~text
For \(d\ge4\) the set of these masses is even dense modulo every \(q>0\) (Corollary 10).
~~~~

NEW:

~~~~text
For \(d\ge4\) the set of these masses is moreover dense modulo every \(q>0\) (Corollary 10).
~~~~


---

## C37. Small corrections to passages which are new in version 2

**Kind:** minor (only version 2)

**Sections:** v2, §0 (Theorem 9); §9, "Not settled", items 7 and 8; references [CSZ], [LZ]


**Place:** version 2, line 13. (only version 2)

OLD:

~~~~text
whose masses are \(c\,m_1m_2+c'(\frac{m_1}{m_2}+\frac{m_2}{m_1})+o(1)\), \(c'>0\).
~~~~

NEW:

~~~~text
whose masses are \(c\,m_1m_2+c'(\frac{m_1}{m_2}+\frac{m_2}{m_1})+o(1)\) as \(m_1,m_2\to\infty\) with \(m_1/m_2\) fixed, \(c'>0\).
~~~~

**Place:** version 2, line 664. (only version 2)

OLD:

~~~~text
construct for \(N\ge2\), \(k\ge7\) solutions \(u\) with \(E(u)=k(m+2n)E(w)+o(1)\), \(w\) the ground state; here \(E=\frac12M\), so
~~~~

NEW:

~~~~text
construct for \(N\ge2\), \(k\ge7\) and certain arbitrarily large integers \(m,n\) solutions \(u\) with \(E(u)=k(m+2n)E(w)+o(1)\) as the distance of neighbouring bumps tends to infinity, \(w\) the ground state; for \(p=1+\frac4N\) every bound state satisfies \(E=\frac12M\), so
~~~~

**Place:** version 2, line 665. (only version 2)

OLD:

~~~~text
only for \(q\) outside a countable set (Remark 3.3).
~~~~

NEW:

~~~~text
only for \(q\) outside a countable set (Remark 3.3). We do not know it for \(q=\|Q\|^2\), because we do not know whether \(c_d/\|Q\|^2\) is irrational.
~~~~

**Place:** version 2, line 1001. (only version 2)

OLD:

~~~~text
arXiv:1703.04016v4 (28 June 2021).
~~~~

NEW:

~~~~text
arXiv:1703.04016v4 (28 June 2021); Mem. Amer. Math. Soc. 275 (2022), no. 1347.
~~~~

**Place:** version 2, line 995. (only version 2)

OLD:

~~~~text
J. London Math. Soc. 110 (2024), no. 3.
~~~~

NEW:

~~~~text
J. London Math. Soc. 110 (2024), no. 3, e12974.
~~~~


---

## C38. Typographical corrections

**Kind:** typo

**Sections:** §1.3, after Theorem 1; Theorem 3 (a), (c)


**Place:** version 1, line 55; version 2, line 57.

OLD:

~~~~text
with exactly \(k\) zeros in \(0<|x|<\infty\), such that*
~~~~

NEW:

~~~~text
with exactly \(k\) zeros as functions of \(|x|\in(0,\infty)\), such that*
~~~~

**Place:** version 1, line 63; version 2, line 65.

OLD:

~~~~text
with exactly \(k\) zeros in \(0<|x|<\infty\), which decay exponentially
~~~~

NEW:

~~~~text
with exactly \(k\) zeros as functions of \(|x|\in(0,\infty)\), which decay exponentially
~~~~

**Place:** version 1, line 718; version 2, line 727.

OLD:

~~~~text
Direct numerical solutions of the reduced elliptic equation give \(28.91,\ 179.9,\ 1280.1,\ 10092\).
~~~~

NEW:

~~~~text
Direct numerical solutions of the reduced elliptic equation give for \(m(M_m-c_dm)\) the values \(28.91\) (\(d=3\), \(m=24\)) and \(179.9,\ 1280.1,\ 10092\) (\(d=4,5,6\), \(m=20\)).
~~~~

**Place:** version 2, line 737. (this text for version 2)

OLD:

~~~~text
All programs are started without arguments, e.g. `python3 verify_int.py`; those with `arb` in the name need python-flint.
~~~~

NEW:

~~~~text
The programs `verify_*.py` and `explicit_m.py` are started without arguments, e.g. `python3 verify_int.py`; `explicit_m.py` and those with `arb` in the name need python-flint. `vortex2d.py`, `ring_d.py` and `two_momenta_d4.py` need NumPy and SciPy; `ring_d.py` has five arguments (\(d\), a list of \(m\), \(N_x\), \(N_z\), \(L\)).
~~~~

**Place:** version 1, line 726. (this text for version 1)

OLD:

~~~~text
All programs are started without arguments, e.g. `python3 verify_int.py`; those with `arb` in the name need python-flint.
~~~~

NEW:

~~~~text
The programs `verify_*.py` and `explicit_m.py` are started without arguments, e.g. `python3 verify_int.py`; `explicit_m.py` and those with `arb` in the name need python-flint. `vortex2d.py` and `ring_d.py` need NumPy and SciPy; `ring_d.py` has five arguments (\(d\), a list of \(m\), \(N_x\), \(N_z\), \(L\)).
~~~~

**Place:** version 1, line 683; version 2, line 690.

OLD:

~~~~text
and those on the other side blow up in the log–log regime.
~~~~

NEW:

~~~~text
and those on the other side blow up in the log–log regime, \(\|\nabla u(t)\|\sim C\,(\log|\log(T-t)|)^{1/2}(T-t)^{-1/2}\).
~~~~


---

## C39. Consequences of APPENDICES-FINAL.md

**Kind:** minor (only version 2)

Appendix A and Appendix B of version 2 (from the heading "Appendix A" to the line before "References") are replaced by the text of the file APPENDICES-FINAL.md (its Sections 2 and 3; its Section 4 lists the changes). Theorem 11 does not use the theorem of Lin and Zeng any more. Remark A.1 of version 2 is removed; its numerical values go to Section 12.

**Place:** Section 0, bullet "Theorem 11". (only version 2)

OLD:

~~~~text
(\(d=2\), Appendix B; uses a theorem of Lin and Zeng)
~~~~

NEW:

~~~~text
(\(d=2\), no computer, Appendix B)
~~~~

**Place:** Section 11, "Blow-up with a residual". (only version 2)

OLD:

~~~~text
The linear estimate which we use is due to Lin and Zeng [LZ].
~~~~

NEW:

~~~~text
The linear estimate which we use (exponential trichotomy with polynomial growth on the centre space) is a special case of a theorem of Lin and Zeng ([LZ], Theorem 2.2); Appendix B contains a direct proof for our operator.
~~~~

**Place:** Section 12. (only version 2)

OLD:

~~~~text
* Theorem 9: see Remark A.1.
~~~~

NEW:

~~~~text
* Theorem 9, \(d=4\) (`num/two_momenta_d4.py`): \(c=4895.8248\), \(c'=620.218\); for \((m_1,m_2)=(10,10),(20,20),(30,30),(20,40)\) the computed values of \(\big(M-cm_1m_2\big)/\big(\frac{m_1}{m_2}+\frac{m_2}{m_1}\big)\) are \(621.18\), \(620.46\), \(620.33\), \(620.39\).
~~~~

**Place:** Section 13. (only version 2)

OLD:

~~~~text
`two_momenta_d4.py` (Remark A.1)
~~~~

NEW:

~~~~text
`two_momenta_d4.py` (Section 12)
~~~~


---

## C40 and C41. The second half of the question: separate notes for d = 1 and d = 2

**Kind:** addition (Section 10.4 and four references), and five sentences which it makes out of date

**Sections:** §0; §10; References

RESULT.md calls the second half of the question open. In the meantime two separate notes prove statements of type (I), with a manifold in a fixed space of initial data: one for $`d=1`$ (C40) and one for $`d=2`$ (C41). Each note was audited by two external auditors; the separate proof of the Spectral Property, on which the second note can be based, was audited by one. All these audits have ended without a mathematical error. The sentences of Section 10 about the literature stay as they are. Earlier versions of this list had C40 and C41 as two entries, C41 with a condition; this entry replaces both.

The places are given for version 2 and for the published file (version 2 with a heading). The OLD texts do not overlap with those of C1 to C39, so this entry can be applied with or without them.

**Place 1:** Section 0, first paragraph. (Version 2, line 7; published file, line 24.)

OLD:

~~~~text
Dimension one, the refined question (is every concentrated mass a sum of masses of bound states?) and the second half (stability of the Bourgain–Wang solutions) remain open.
~~~~

NEW:

~~~~text
Dimension one (for this first half) and the refined question (is every concentrated mass a sum of masses of bound states?) remain open. The second half (stability of the Bourgain–Wang solutions for data in sets of finite codimension) is not treated in this text. Two separate notes prove statements of this kind for \(d=1\) and \(d=2\), the two dimensions of [BW]; for \(d=2\) the proof is computer-assisted at one point. See Section 10.4.
~~~~

**Place 2:** Section 10, first paragraph. (Version 2, line 673; published file, line 690.)

OLD:

~~~~text
This section is a summary of the literature. We prove nothing new here.
~~~~

NEW:

~~~~text
Sections 10.1 to 10.3 are a summary of the literature; we prove nothing new here. Section 10.4 quotes theorems which are proved in two separate notes.
~~~~

**Place 3:** Section 10.2, table, row "Krieger–Schlag". (Version 2, line 689; published file, line 706.)

OLD:

~~~~text
The only result of type (I) that we know.
~~~~

NEW:

~~~~text
The only result of type (I) that we found in the literature.
~~~~

**Place 4:** Section 10.3, item 2. (Version 2, line 699; published file, line 716.)

OLD:

~~~~text
2. \(d=2\): every statement of type (I).
~~~~

NEW:

~~~~text
2. \(d=2\): every statement of type (I) (but see Section 10.4).
~~~~

**Place 5:** Section 10.3, last sentence; the new Section 10.4 follows it. (Version 2, line 702; published file, line 719.)

OLD:

~~~~text
So the second half of the question is settled in the sense (F) for \(d=1,2\), partly in the sense (I) for \(d=1\), and it is open otherwise.
~~~~

NEW:

~~~~text
So in the literature the second half of the question is settled in the sense (F) for \(d=1,2\), partly in the sense (I) for \(d=1\), and it is open otherwise.

### 10.4 Two separate notes on the sense (I)

Let \(S\) be the solution (2.1) with \(W=Q\), let \(N\ge8\) be even, and let \(X_k=\{f\in H^k(\mathbb R^d):\langle x\rangle^kf\in L^2\}\) for integers \(k\ge1\).

**\(d=1\)** (proved in [St1], without a computer). *There is a real-analytic submanifold \(\mathcal M\) of \(X_N\) of real codimension exactly \(2N+6\) which contains \(S(-1)\), such that every solution \(u\) with \(u(-1)\in\mathcal M\) exists on \([-1,0)\) and blows up at \(t=0\) like \(S\): \(\|u(t)-S(t)\|_{X_{N/2}}\le C\|u(-1)-S(-1)\|_{X_N}\), \(u(t)-S(t)\to z^*\) in \(X_{N/2}\), and \(|u(t)|^2dx\rightharpoonup\|Q\|^2\delta_0+|z^*|^2dx\). The map \(u(-1)\mapsto z^*\) is one-to-one from \(\mathcal M\) onto a neighbourhood of \(0\) in \(\{z\in X_N:z^{(j)}(0)=0\ \text{for}\ j<N\}\).*

**\(d=2\)** (proved in [St2], computer-assisted at one point). *The same holds for the cubic equation in the plane, without any assumption of symmetry, with the codimension \(N(N-1)+8\), with \(X_{N/2-1}\) in place of \(X_{N/2}\), and with the space \(\{z\in X_N:\partial^\alpha z(0)=0\ \text{for}\ |\alpha|\le N-2\}\).* The proof uses the Spectral Property for \(d=2\), a refereed computer-assisted result ([FMR], Theorem 2); the numerical errors are not bounded rigorously in [FMR]. A complete proof of it in which all computations have rigorous error bounds is given in the separate document [St3]. Everything else is proved in [St2].

So for \(d=1,2\) the second half of the question has a positive answer in the sense (I), with a manifold in one fixed space of initial data. In these theorems the blow-up time, the blow-up point, the scaling, the velocity and the phase are those of \(S\), and the regular part \(z^*\) vanishes to high order at the blow-up point. It is not claimed that the codimension is optimal. The theorem of Krieger and Schlag for \(d=1\) (Section 10.2) does not need this flatness and, apart from the symmetries, it loses only one condition; in this respect it is stronger. Open remain codimension one (Perelman's conjecture), a manifold of data whose regular parts need not be flat at the blow-up point, and every \(d\ge3\).

[St1], [St2] and [St3] were written by AI agents and audited by other AI agents, who found no mathematical error. They are not refereed, and no human has checked them.
~~~~

**Place 6:** References, before [IW]. (Version 2, line 998; published file, line 1015.) This entry is needed only if C35 is not applied; C35 contains the reference [FMR], too.

OLD:

~~~~text
* [IW] J. Iaia, H. Warchall,
~~~~

NEW:

~~~~text
* [FMR] G. Fibich, F. Merle, P. Raphaël, *Proof of a spectral property related to the singularity formation for the \(L^2\) critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13. Read.
* [IW] J. Iaia, H. Warchall,
~~~~

**Place 7:** References, before [SZ]. (Version 2, line 1014; published file, line 1031.)

OLD:

~~~~text
* [SZ] G. Simpson, I. Zwiers,
~~~~

NEW:

~~~~text
* [St1] *Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data (quintic NLS on the line)*, separate note, corrected version of 30 December 2026.
* [St2] *Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data: the cubic NLS in the plane*, separate note, corrected version of 30 December 2026.
* [St3] *The spectral property of Fibich–Merle–Raphaël in dimension 2*, computer-assisted proof with three programs, separate document, corrected version of 30 December 2026.
* [SZ] G. Simpson, I. Zwiers,
~~~~


---

## O1 (optional addition). Non-integer concentrated masses for an open set of data with symmetry (d = 2)

**Kind:** addition; it can be left out without any change of the rest.

Within the class of data $`e^{im\theta}A(r)\in\Sigma`$, $`d=2`$, non-integer concentrated masses occur for an *open* set of data, for all $`m`$ outside a set of density zero, without a spectral property. This follows from Theorem 2, from [FG2], Theorem 24 (a short proof is included) and from the virial identity.

**Place:** version 1, line 711; version 2, line 720.

OLD:

~~~~text
**Several bubbles at one point.** For \(d=2\) and every
~~~~

NEW:

~~~~text
**A statement for open sets of data with symmetry (\(d=2\)).** Let \(m\ge1\), let \(\mathcal X_m\) be the space of all \(e^{im\theta}A(r)\in\Sigma\), and let \(W_m\) be the state of Theorem 2.

*(a) If \(u_0\in\mathcal X_m\) and the solution \(u\) blows up at a finite time \(T\), then \(\liminf_{t\to T}\int_{|x|<\epsilon}|u(t)|^2dx\ge M_m\) for every \(\epsilon>0\) ([FG2], Theorem 24).*

*(b) Let \(M_m\notin\|Q\|^2\mathbb Z\) and \(k=[M_m/\|Q\|^2]\). The set \(\{u_0\in\mathcal X_m:E(u_0)<0,\ \|u_0\|^2<(k+1)\|Q\|^2\}\) is open in \(\mathcal X_m\) and contains \((1+\varepsilon)W_m\) for all small \(\varepsilon>0\). Each solution with data in this set blows up in finite time, and for every \(\epsilon>0\) all limit values of \(\int_{|x|<\epsilon}|u(t)|^2dx\), \(t\to T\), lie strictly between \(k\|Q\|^2\) and \((k+1)\|Q\|^2\).*

*Proof.* Let \(E(v)=\frac12\|\nabla v\|^2-\frac14\int|v|^4\). By the definition of \(\Lambda(m^2)\) and (4.4), \(\int|v|^4\le\frac2{M_m}\|\nabla v\|^2\|v\|^2\) for \(v\in H^1\) of the form \(e^{im\theta}f(r)\), so
\[ E(v)\ge\tfrac12\|\nabla v\|^2\Big(1-\frac{\|v\|^2}{M_m}\Big). \]
(a) Let \(\lambda(t)=\|\nabla u(t)\|^{-1}\to0\) and \(v_t(x)=\lambda u(t,\lambda x)\). Then \(\|\nabla v_t\|=1\), \(\|v_t\|=\|u_0\|\), \(E(v_t)=\lambda^2E(u_0)\to0\), so \(\int|v_t|^4\to2\). The functions \(e^{-im\theta}v_t\) are radial and bounded in \(H^1\). So for a subsequence \(v_t\to V\) weakly in \(H^1\) and strongly in \(L^4\); \(V\ne0\) has the form \(e^{im\theta}f(r)\), and \(E(V)\le0\), hence \(\|V\|^2\ge M_m\). For every \(R\), \(\int_{|x|<\epsilon}|u(t)|^2=\int_{|x|<\epsilon/\lambda}|v_t|^2\ge\int_{|x|<R}|v_t|^2\to\int_{|x|<R}|V|^2\). Let \(R\to\infty\).
(b) \(E(u_0)<0\) gives finite-time blow-up by the virial identity. The limit values are \(\ge M_m>k\|Q\|^2\) by (a) and \(\le\|u_0\|^2<(k+1)\|Q\|^2\). Since \(\int|W_m|^4=2\|\nabla W_m\|^2\), \(E((1+\varepsilon)W_m)=\frac12\|\nabla W_m\|^2\big((1+\varepsilon)^2-(1+\varepsilon)^4\big)<0\). ∎

By Corollary 4 and Remark 3.2 the hypothesis of (b) holds for all \(m\) outside a set of density zero, and for example for \(m=3\). So within this symmetry class non-integer concentrated masses occur for an open set of data, without any spectral property. *(Remark of 30 December 2026: here "concentrated masses" means the limit values of the mass in small balls along sequences \(t_j\to T\), as in (b). That \(|u(t)|^2dx\) converges for \(t\to T\) is not proved here.)* By [FG2], Lemma 17, this is false without the symmetry in the following sense: there are data \(A_0(x)e^{im\theta}\), \(A_0\) real, with mass arbitrarily close to \(\|Q\|^2\) which blow up.

**Several bubbles at one point.** For \(d=2\) and every
~~~~


---

End of the list.
