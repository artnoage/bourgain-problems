*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, about the paper `papers/p133-concentrated-mass-at-blow-up.tex` in the version before the corrections. The agent had no part in writing the paper. Its findings F1 (with text (a)), F2 to F6, F8 and F11, and parts of F7, F9 and F10 are carried out in the published version, so the line numbers below belong to the older file. The lemma in F1, text (b), is not used in the paper and has not been checked by anybody else. No human has checked the paper or this report. sha256 of the original report: 7400faf5a65a2b20d420957d51cfb26ab5a33c4eb949745037820983700d5ee8.*

# Referee report on the paper P133: concentrated mass at blow-up for the L²-critical NLS

*Written by an independent AI agent. No human has checked this report.*

30 December 2026.

**Object.** "The mass concentrated at blow-up by the \(L^2\)-critical nonlinear Schrödinger equation is not always an integer multiple of the ground state mass", file `p133-concentrated-mass-at-blow-up.tex` (2008 lines), sha256 `4abcec266bd905b2a476935e3872447e315c89c2bc4eb9526bf522d043b1a43f` (the expected value). PDF: 44 pages, sha256 `2850141c8c330bc1aee2510dcaedf6370afb91c039f93b68c40c539324c75fc2`. "l." means a line of this .tex file. The numbers of the statements are those printed in the PDF; they are used below.

**What was done.** I read the whole text, appendices included, and derived every numbered statement and every displayed formula again. I opened the older notes and their audits only after I had formed my own opinion on the corresponding section. Formulas were tested numerically where this was cheap; this is floating point evidence, not proof. Quotations were compared with the sources that are openly available.

---

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

I found no mathematical error and no gap in any proof. Every numbered statement is VALID as printed. The fixes concern one sentence of the introduction that is stronger than the proposition behind it (F1), one credit (F2), and three small points of wording (F3 to F5). For F1 I give a corrected sentence and, as an alternative, a short lemma with a complete proof that makes the printed sentence true. F6 to F14 are optional.

| Statement | Lines (statement; proof) | Verdict |
|---|---|---|
| Theorem 1 (one angular momentum) | 110–120; 579–968 | **VALID** |
| Theorem 2 (\(d=2\), every \(m\)) | 124–129; 338–508 | **VALID** |
| Corollary 3 (the answer) | 133–140; 319–329 | **VALID** |
| Corollary 4 (total mass) | 146–148; 1093–1101 | **VALID** |
| Theorem 5 (two angular momenta) | 154–164; 1207–1599 | **VALID** |
| Corollary 6 (dense modulo \(\|Q\|^2\)) | 166–168; 1199–1205 | **VALID** |
| Theorem 7 (residual) | 172–177; 1604–1902 | **VALID** |
| Lemma 2.1 (decay, two identities) | 240–246; 248–254 | **VALID** |
| Lemma 2.2 (pseudo-conformal transformation) | 258–264; 266–277 | **VALID** |
| Proposition 2.3 (explicit solutions) | 281–291; 293–299 | **VALID** |
| Lemma 3.1 (arithmetic) | 305–307; 309–315 | **VALID** |
| Remark 3.2 | 333–336 | **VALID** |
| Lemma 4.1 (minimisers) | 366–371; 373–393 | **VALID** |
| Lemma 4.2 (inequality on the line) | 426–432; 434–440 | **VALID** |
| Proposition 4.3 (\(3F^2<DHN^2\)) | 444–449; 451–487 | **VALID** |
| Proposition 4.4 (Fibich–Gavish) | 515–529; 531–559 | **VALID** |
| Proposition 4.5 (open set within the class) | 561–567; 569–575 | **VALID**; its summary in l. 150 is too strong, see F1 |
| Lemma 5.1 (symmetric criticality) | 613–622; 624–640 | **VALID** |
| Lemma 5.2 (uniform Sobolev inequality) | 644–649; 651–682 | **VALID** |
| Lemma 5.3 (approximate solutions) | 711–722; 724–751 | **VALID** |
| Lemma 5.4 (uniform invertibility) | 768–770; 772–794 | **VALID** |
| Lemma 5.5 (reduction) | 799–805; 807–827 | **VALID** |
| Lemma 5.6 (critical point) | 838–840; 842–852 | **VALID** |
| Lemma 5.7 (\(L\Psi=h\)) | 857–859; 861–875 | **VALID** |
| Lemma 5.8 (second order) | 877–882; 884–902 | **VALID** |
| Remark 5.9 | 970–976 | **VALID** |
| Remark 5.10 | 978–980 | **VALID** |
| Lemma 6.1 (several points) | 986–992; 996–1091 | **VALID** |
| Proposition 7.1 (\(d=1\)) | 1107–1109; 1113–1115 | **VALID** |
| Proposition 7.2 (soliton resolution) | 1122–1136; 1138–1156 | **VALID** (a conditional statement) |
| Proposition 7.3 (countability, \(d=2\)) | 1165–1167; 1169–1191 | **VALID** |
| Lemma A.1 (symmetric criticality) | 1228–1237; 1239–1251 | **VALID** |
| Lemma A.2 (uniform Sobolev inequality) | 1255–1260; 1262–1303 | **VALID** |
| Lemma A.3 (approximate solutions) | 1330–1341; 1343–1368 | **VALID** |
| Lemma A.4 (uniform invertibility) | 1386–1388; 1390–1412 | **VALID** |
| Lemma A.5 (reduction) | 1417–1423; 1425–1445 | **VALID** |
| Lemma A.6 (critical point) | 1456–1458; 1460–1472 | **VALID** |
| Lemma A.7 (\(L\Psi_i=h_i\)) | 1477–1479; 1481–1495 | **VALID** |
| Lemma A.8 (second order) | 1497–1502; 1504–1523 | **VALID** |
| Remark A.9 | 1601–1603 | **VALID** |
| Proposition B.1 (residual) | 1616–1622; 1628–1902 | **VALID** |
| Lemma B.2 (flatness) | 1640–1645; 1647–1675 | **VALID** |
| Proposition B.3 (trichotomy) | 1720–1728; 1732–1808 | **VALID** |
| Lemma B.4 (weighted bounds) | 1812–1818; 1820–1835 | **VALID** |
| Lemma B.5 (integrals) | 1843–1849; 1851–1857 | **VALID** |
| Remark B.6 | 1904–1910 | **VALID** |
| Remark B.7 | 1912–1914 | **VALID** |

The parts without a number are also correct: decay and smoothness for \(d=2\) (l. 400–421), the upper bound (l. 495–510), the remark after Proposition 4.5 (l. 577), positivity and smoothness (l. 936–968, 1554–1599), the remark after Proposition 7.2 (l. 1158), the paragraph on the dimension of \(\mathcal G^\beta\) (l. 1610–1614), and the construction of the regular part (l. 1628–1638).

---

## 2. Findings

### F1. l. 150, summary of Proposition 4.5: one sentence is stronger than the proposition. Minor. Repair complete.

*What is wrong.* "For \(d=2\) and data of the form \(e^{im\theta}f(\rho)\) concentrated masses that are not integer multiples of \(\|Q\|^2\) occur for an open set of data within this class (Proposition 4.5)". By the definition in l. 106, a solution concentrates a mass at a point only if \(|u(t)|^2dx\) *converges* as \(t\uparrow T\). Proposition 4.5 and l. 577 speak only of limit values of the mass in small balls and of limit measures along sequences \(t_j\uparrow T\). Convergence does not follow from the theorem of Fibich and Gavish. The older audits did not cover this section; the sentence goes back to `CORRECTIONS.md`, item O1, which proves only the statement on limit values and then says that "non-integer concentrated masses occur for an open set of data". (For all \(H^1\) data convergence is claimed in the preprint [Zh26], which the paper rightly does not use.)

*Text (a), if only the wording is changed.* "For \(d=2\) there is a set of data of the form \(e^{im\theta}f(\rho)\), open within this class, for which the solution blows up and every limit value of the mass in a small ball around \(0\) lies strictly between two consecutive integer multiples of \(\|Q\|^2\) (Proposition 4.5); this follows from a theorem of Fibich and Gavish."

*Text (b), if the printed sentence is to be kept: add the following lemma after Proposition 4.5.*

> **Lemma.** Let \(d=2\), \(m\ge1\) and \(u_0\in\Sigma\cap\mathcal V_m\), and let the solution \(u\) with the data \(u_0\) blow up at \(T<\infty\). Then \(|u(t)|^2dx\rightharpoonup\mathfrak m\) as \(t\uparrow T\) with a finite radial measure \(\mathfrak m\). So \(u\) concentrates at \(0\) the mass \(\mathfrak m(\{0\})\), and \(\mathfrak m(\{0\})\in[M_m,\|u_0\|^2]\) by Proposition 4.4(d).
>
> *Proof.* Write \(u=e^{im\theta}f(t,\rho)\).
>
> (1) Let \(\phi=\phi(\rho)\in C^4\) be a function with the following properties: \(\phi=0\) for \(\rho\le R\), where \(R>0\); \(\phi',\phi''\ge0\) and \(\phi'/\rho\le A\phi''\); the derivatives of order 2, 3 and 4 are bounded; \(\psi=(\Delta\phi)^{1/2}\) is bounded and Lipschitz on \([R,\infty)\). Let \(y(t)=\int\phi|u|^2dx\). The virial identity with the weight \(\phi\) is
> \[y''=4\int\Bigl(\phi''|f_\rho|^2+\frac{m^2\phi'}{\rho^3}|f|^2\Bigr)dx-\int\Delta\phi\,|f|^4dx-\int\Delta^2\phi\,|f|^2dx;\]
> for data in \(\Sigma\) it follows from the case of smooth data by continuous dependence. We have \(\psi(R)=0\), and \(d\rho\le\frac1{2\pi R}2\pi\rho\,d\rho\) for \(\rho\ge R\). Hence
> \[\sup_{\rho\ge R}\psi|f|^2\le\int_R^\infty\bigl|(\psi|f|^2)'\bigr|d\rho\le\frac1{2\pi R}\Bigl(\|\psi'\|_\infty\|u_0\|^2+2\|u_0\|\Bigl(\int\psi^2|f_\rho|^2dx\Bigr)^{1/2}\Bigr).\]
> As \(\psi^2=\phi''+\phi'/\rho\le(1+A)\phi''\), it follows that
> \[\int\Delta\phi\,|f|^4dx\le\|\psi\|_\infty\|u_0\|^2\sup_{\rho\ge R}\psi|f|^2\le C+4\int\phi''|f_\rho|^2dx .\]
> So \(y''\ge-C\) on \([0,T)\). Moreover \(y\) is bounded, because \(\phi\le C(1+\rho^2)\) and \(\int|x|^2|u|^2dx\) is a polynomial in \(t\). So \(y+\frac C2t^2\) is convex and bounded on \([0,T)\), and \(y(t)\) has a limit as \(t\uparrow T\).
>
> (2) The function \(\Phi(\rho)=q(\rho-R)\) with \(q(s)=\frac{s^6}{1+s^4}\) for \(s>0\) and \(q(s)=0\) for \(s\le0\) has these properties with \(A=2\). Indeed
> \[q'=\frac{2s^5(s^4+3)}{(1+s^4)^2},\qquad q''=\frac{2s^4(s^8+15)}{(1+s^4)^3},\qquad 2sq''-q'=\frac{2s^5\bigl((s^4-2)^2+23\bigr)}{(1+s^4)^3}>0\qquad(s>0),\]
> so \(\Phi'/\rho\le2\Phi''\). Moreover \(\Delta\Phi=s^4H(s)\) with a smooth positive function \(H\) on \([0,\infty)\), and \(s^4H(s)\to4\) as \(s\to\infty\). So \(\psi=s^2H^{1/2}\) is bounded and Lipschitz.
>
> (3) Let \(\phi_0\in C_c^\infty((R_0,\infty))\) with \(R_0>0\), and put \(R=R_0/2\). On \([R_0,\infty)\) the functions \(\Phi''\) and \(\Phi'/\rho\) are bounded below by positive constants. So for large \(K\) the function \(\phi_0+K\Phi\) has the properties in (1) with \(A=6\). We apply (1) to \(\phi_0+K\Phi\) and to \(\Phi\) and see that \(\int\phi_0|u(t)|^2dx\) converges. As \(|u(t)|^2\) is radial and the mass is constant, \(\int\varphi|u(t)|^2dx\) converges for every \(\varphi\in C_c(\mathbb R^2\setminus\{0\})\). Since the mass is constant and \(\int|x|^2|u(t)|^2dx\) is bounded, no mass escapes to infinity, and the mass that is missing in \(\mathbb R^2\setminus\{0\}\) sits at \(0\). This is the claim. ∎

I checked the localised virial identity numerically for \(m=0,1,2\) with this weight (agreement to 13 digits) and the formulas for \(q\) with a computer algebra system.

### F2. l. 197: two of the closest precedents are cited only for "auxiliary functions". Minor (credit).

*What is wrong.* "The closest precedents of Theorem 1 that we know are the following" names D'Aprile and Mahmoudi–Malchiodi–Montenegro. The function \(v(x)=R_m(mx)\) solves \(-\varepsilon^2\Delta v+(1+\rho^{-2})v=v^p\) with \(\varepsilon=1/m\), and for equations of this type [BDV12] and [BCN16] prove theorems that are at least as close.

* [BDV12, Theorem 3] (arXiv:1009.2600v1, p. 5): positive solutions of \(-\varepsilon^2\Delta u+V(x)u=K(x)f(u)\) in \(\mathbb R^N\) that concentrate on a \(k\)-sphere, for \(V,K\in C(\mathbb R^N\setminus\{0\},\mathbb R_+)\) and \(f\) subcritical in dimension \(N-k\). With \(k=1\), \(K=1\) and the critical power the auxiliary function is \(\rho V^{3/2}\), here \(\rho(1+\rho^{-2})^{3/2}\) with its minimum at \(\rho=\sqrt2\). For \(d=2\) and \(V=1+\rho^{-2}\) all hypotheses hold, with their conditions \((\mathcal G_0^2)\) and \((\mathcal G_\infty^2)\), and the solutions are radial. So for \(d=2\) and large \(m\) the existence of a positive state and its concentration on the circle are a special case of this theorem. For \(d\ge3\) the potential is singular on the whole axis \(\{\rho=0\}\), so the hypotheses as they are stated do not cover it.
* [BCN16, Theorem 1.1 and Section 7] (arXiv:1509.07464v1): the analogous result for \(d=3\) with a magnetic potential \(A\in C^1\). The equation (7.3) there would be the equation of \(R_m\) for \(V=1\) and the potential \(c(\rho)=1/\rho\); this one is excluded by \(A\in C^1\).

*Text* (after the sentence on Mahmoudi, Malchiodi and Montenegro). "The function \(v(x)=R_m(mx)\) solves \(-\varepsilon^2\Delta v+(1+\rho^{-2})v=v^p\) with \(\varepsilon=1/m\). For equations \(-\varepsilon^2\Delta v+V(\rho,|z|)v=v^p\) with potentials that are continuous outside the origin Bonheure, Di Cosmo and Van Schaftingen [BDV12, Theorem 3] construct positive solutions that concentrate on circles, and Bonheure, Cingolani and Nys [BCN16, Theorem 1.1 and Section 7] do this for \(d=3\) with a magnetic potential of class \(C^1\). The auxiliary function of [BDV12] is \(\rho V^{3/2}\) for the critical power; for \(V=1+\rho^{-2}\) this is the reduced function below. For \(d=2\) the theorem of [BDV12] covers \(V=1+\rho^{-2}\); for \(d\ge3\) this potential is singular on the whole axis and is not covered by the hypotheses as they are stated. We found the second term of the mass in none of these papers."

The claim of novelty in l. 201 ("for \(d\ge3\) the concentration of \(W_m\) on a circle for the equation itself", and the second term) can stay.

### F3. l. 131: \(0<\varepsilon_m\to0\). Minor (wording).

For Theorem 1 the sign is known only for large \(m\). *Text:* "with a constant \(C\) and with \(\varepsilon_m\to0\) and \(\varepsilon_m>0\) for all large \(m\)". The proofs use only this (l. 322, 1096).

### F4. l. 195–197: no pointer to the credits for several angular momenta. Minor (credit).

The credits for bound states with several angular momenta (P.-L. Lions as reported in [CGNT08, p. 31]; Feng and Stanislavova) appear only in Remark A.9. *Text*, at the end of l. 197: "For states with several angular momenta see Remark A.9."

### F5. l. 1916–1918, Provenance: to be updated.

l. 1916 lists parts that "are not covered by the audit", and l. 1918 begins with "This paper itself was not audited; the AI agent that wrote it checked every step again." Both are out of date after this report. *Text* for this first sentence of l. 1918 (the rest of l. 1918 stays): "The AI agent that wrote this paper checked every step again. Another AI agent then audited a fixed version of the paper. It derived every numbered statement again, including the parts named above and the proof that \(\mathcal G^\beta\) has infinite dimension, and found no error and no gap in the proofs. It asked for small changes of wording and credit, which are made here." In l. 1916 replace "are not covered by the audit" by "are not covered by that audit". If text (b) of F1 is used, the new lemma comes from this report and has not been checked by a second agent; this should be said as well.

### F6. l. 956 (Section 5.10, for Theorem 1) and l. 1579 (Appendix A.11, for Theorem 5): "As in Section 4.3". Optional (detail of a proof).

In Section 4.3 \(W\) is bounded and \(\|\nabla\eta_\delta\|_{L^1}\to0\) is used. Here \(v\) is known only to be in \(L^2\) at this point. The bound that is needed instead, \(\|\nabla\eta_\delta\|_{L^2(K)}\to0\), is stated in the same sentence, so the argument is complete. *Possible addition:* "(\(v\) is not yet known to be bounded; instead one uses \(|\int v\varphi\,\partial_j\eta_\delta|\le\|\varphi\|_\infty\|v\|_{L^2}\|\nabla\eta_\delta\|_{L^2(\operatorname{supp}\varphi)}\to0\))".

### F7. l. 193: a further table. Optional (credit).

[FG08b, Table 1, p. 2707] gives \(\int R_m^2\rho\,d\rho\) for \(m=1,\dots,10\) (7.68, 14.26, 21.05, 27.90, …). It could be cited next to [FG08a, Table I].

### F8. l. 195: "Otherwise one needs to know that \(M_m\ne8\sqrt3\,\pi m\) for large \(m\)". Optional (precision).

If \(8\sqrt3\,\pi/\|Q\|^2\) is rational but not an integer, then \(M_m=8\sqrt3\,\pi m+O(1/m)\) already gives infinitely many \(m\) with \(M_m\notin\|Q\|^2\mathbb Z\). For the plain answer "no" the inequality is needed only if the quotient is an integer (numerically it is \(3.72\)). For density zero the sentence is right as printed. *Text:* "Otherwise one needs, for the statement on density zero, that \(M_m\ne8\sqrt3\,\pi m\) for large \(m\)".

### F9. l. 184, 197 and 577. Optional (precision of three references).

* l. 184: [YRZ18, p. 18] mention "some corrections" to [FMR06] (an erratum that they cite as a personal communication). Their own computations for \(d=2,3,4\) give the same conclusion (pp. 36–37). One could cite them for these dimensions as well.
* l. 197: [MMM09, Theorem 1.1] also assumes that the momentum constant is small (\(0\le A<A_0\)) and gives solutions only for a sequence \(\varepsilon_k\to0\).
* l. 577: one could recall [SZ11, Theorem 1.1]: under the spectral property (numerically assisted for \(m=1\)) an open set within the class \(e^{i\theta}f\) concentrates exactly the mass \(M_1\), and numerically \(M_1\approx4.13\,\|Q\|^2\).

### F10. l. 195: Benci and D'Aprile. Optional (credit).

They are mentioned only through [Mi07, p. 2]. Their paper is V. Benci, T. D'Aprile, *The semiclassical limit of the nonlinear Schrödinger equation in a radial potential*, J. Differential Equations 184 (2002), 109–138. I could not open it. By its review (MR1929149) it treats positive solutions \(e^{i(M\theta+Et)/\hbar}v(\rho)\) in the plane for radial potentials and the powers \(|\psi|^{q-2}\psi\) with \(2<q<6\), and \(q=4\) is the critical power. The introduction of [DA03] reports that these solutions concentrate on a circle around \(0\) as \(\hbar\to0\). For a constant potential this is the regime of \(R_m\) with large \(m\). I do not know whether their hypotheses admit a constant potential. A direct reference would be fair.

### F11. Bibliography, l. 1946, 1968, 1986. Optional.

* [KK19] has appeared: Mem. Amer. Math. Soc. 284 (2023), no. 1409.
* [Col05] has a printed version: Contemp. Math. 428 (2007), 43–50 (not seen by me).
* [MR05]: the page numbers refer to "the authors' preprint", but the reader is not told where it is. It is in the [web archive](http://web.archive.org/web/20110401125351/http://www.math.univ-toulouse.fr/~raphael/Publications/nlsmassedirac.pdf) (web page of P. Raphaël, 33 pages, PDF of 7 October 2008).

### F12. l. 1176: the analytic implicit function theorem has no reference. Optional.

It is a textbook theorem. For \(d=2\) the map is a continuous polynomial, so it also follows from the holomorphic version after complexification.

### F13. Theorem 1, last sentence. Optional (mathematical remark).

The condition "\(2m/d\) is an integer" is also necessary for \(W_m\in C^\infty\). The argument of l. 948–958 gives \(R_m=\rho^mv\) with \(v>0\) continuous up to \(\rho=0\) for every \(m\). If \(W=W_m\) is smooth, then so is \(|W|^{p+1}=\overline W(W-\Delta W)=\rho^{2m+4m/d}v^{p+1}\). On a line through a point of the axis this is \(|t|^{2m+4m/d}\) times a positive continuous function, and Taylor's formula shows that \(2m+4m/d\) is an even integer.

### F14. l. 97, 184 and 195: three further sources. Optional (documentation).

* Merle, Raphaël and Szeftel (arXiv:1202.5218v1, p. 6; Duke Math. J. 163 (2014), 369–431) write: "… the mass critical problem \(s_c=0\) where the amount of mass focused by the nonlinearity is conjectured to be quantized, see [27]", where [27] is [MR05]. Again there is no formula.
* An earlier partial result, mainly for radial data, on the conjecture of Merle and Raphaël is contained in S. Gao, *A note on blow-up phenomena for mass critical nonlinear Schrödinger equation*, J. Math. Anal. Appl. 377 (2011), 88–109; it is also discussed in [Zh26, p. 3].
* On the note of P.-L. Lions (l. 195, 1602): his own summary is open at zbMATH (Zbl 0606.35027). It says: "We prove the existence of complex solutions for general classes of elliptic semilinear equations in \({\mathbb R}^N\) with \(N\ge2\)", and "Among the examples are included classical fields equations, limit Sobolev exponent equations and Hartree or Hartree-Fock equations". This speaks for the report in [CGNT08, p. 31] but does not settle the matter.

---

## 3. The parts that no outside reader had seen

**Lemma 2.2 (l. 258–277).** Correct for general solutions. With \(\lambda=|t|\): \(\partial_ts=\lambda^{-2}\), \(\partial_ty=y/\lambda\), \(\partial_t\Theta=-|y|^2/4\), \(\nabla\Theta=-y/2\), \(\Delta\Theta=-d/(2\lambda)\). The terms \(\frac{id}{2\lambda}v\), \(\frac i\lambda y\cdot\nabla v\) and \(\frac{|y|^2}4v\) cancel, and \(\frac{dp}2=\frac d2+2\) gives the factor of the nonlinear term. The computation is valid for distributions, because \((t,x)\mapsto(s,y)\) is a diffeomorphism of half spaces and only smooth factors occur. A closed end point is harmless (continuity in time and Duhamel's formula). The operators \(f\mapsto\lambda^{-d/2}f(\cdot/\lambda)e^{ic|x|^2}\) are locally uniformly bounded and strongly continuous on \(\Sigma\), so the map is jointly continuous. The inverse formula is right.

**Lemma 6.1 (l. 986–1091).** Correct for arbitrary bound states, also complex and not radial. I recomputed all exponents: \(\vartheta=\frac d{d+2}\), \(p\vartheta=2-\vartheta\), \(\|\Gamma\|\le C|t|^{-2+\vartheta}e^{-\gamma/|t|}\), \(\|\nabla\Gamma\|\le C|t|^{-3+\vartheta}e^{-\gamma'/|t|}\) with \(\gamma=c_0\delta/4\), \(\gamma'=\nu\gamma\). The substitution \(y=\frac1{|t'|}-\frac1{|t|}\) gives (with Euler's \(\Gamma\)) the bound \(\Gamma(1-\vartheta)\gamma^{\vartheta-1}|t|^{-\vartheta}e^{-\gamma/|t|}\), and this factor \(\gamma^{\vartheta-1}\) is the smallness, since the constants do not depend on the points. The power \(p-1<1\) for \(d>4\) is treated correctly: the weaker rate \(\gamma'=\nu\gamma\) for the gradient closes the estimate, and the contraction is only needed in \(L^{p+1}\) without derivative. The set \(\mathcal B\) is complete, \(\mathcal K(w)\) is continuous in time, and \((p+1,p+1)\) is an admissible pair. The passage to arbitrary points by scaling (l. 994) and the remark on [CLC11] (l. 984: the same conclusion with \(L^2\) in place of \(H^1\)) are right.

**Averaging in Lemma 5.1 (l. 624–640).** Correct. \(T_\alpha\) is \(2\pi\)-periodic because \(m\in\mathbb Z\), and \(\mathcal CT_\alpha\mathcal C=T_{-\alpha}\), so one has a strongly continuous isometric representation of \(O(2)\times O(d-2)\) on a real Hilbert space. The fixed points are exactly \(e^{im\theta}g\) with \(g\) real and depending on \(|z|\). The average is a weak integral of a continuous orbit, and the continuous linear form \(D\mathcal J(W)\) commutes with it. For \(d=3\) the group \(O(1)=\{\pm1\}\) gives functions that are even in \(z\).

**Proposition 7.3 (l. 1165–1191).** Correct. *No* facts on analytic or subanalytic sets in infinite dimension are used. The proof uses three things, and all are available: (i) the implicit function theorem for real-analytic maps between Hilbert spaces, for a map that is a continuous polynomial if \(d=2\); (ii) the Łojasiewicz gradient inequality for a real-analytic function of *finitely many* variables, which is [BM88, Proposition 6.8]; (iii) the Lindelöf property of a separable metric space. \(K\) is compact because \(W_0\) is bounded and tends to \(0\) at infinity, so \(\ker(1-K)\) has finite dimension. The formula \(\nabla g=P\nabla\mathcal J\) holds since \(\nabla\mathcal J\in X_0\) and \(D\eta\) maps into \(X_0^\perp\).

**Section 4.7 (Propositions 4.4 and 4.5, l. 512–577).** Correct. (a) uses \(|\,|f|'|\le|f'|\) and \(M_m=4\pi\Lambda(m^2)\), which gives the constant \(2/M_m\). (b) inserts \(\int|V|^4=2\|\nabla V\|^2\). (c) uses uniqueness to stay in \(\mathcal V_m\). In (d) the functions \(e^{-im\theta}v_j\) are bounded in \(H^1\) and radial, so they are compact in \(L^4\); the limit \(V\) has \(\int|V|^4=2\) and \(E(V)\le0\), and (a) gives \(\|V\|^2\ge M_m\). Proposition 4.5 follows. The statement on limit measures in l. 577 is right (portmanteau theorem for closed balls). Only the summary in l. 150 says more (F1).

**"The space \(\mathcal G^\beta\) has infinite dimension" (l. 1610–1614).** Correct and complete. With \(\kappa=\frac1{\beta-1}\) one has \(\operatorname{Re}\zeta^{-\kappa}\ge cr^{-\kappa}\) in the disc \(|\zeta-r|<c_\beta r\), Cauchy's estimate gives \(k!(c_\beta r)^{-k}e^{-c_\beta r^{-\kappa}}\), and the supremum over \(r\) is \(C^kk!\,k^{(\beta-1)k}\). Products and tensor products stay in the class. The squares \(|x_i-p_i|\le\epsilon\) with \(|p|>2\epsilon\) do not contain \(0\).

---

## 4. The heart of the paper

**(a) Section 5.**
*Uniform Sobolev inequality.* On the slab \(k\le\rho\le k+1\) with \(X=k/m\) the estimate gives the factor \(X^{1/d}\min(X,X^{-1})^{3/d}\le1\); the slab \(k=0\) is treated in \(\mathbb R^d\) with \(\int f^2\le\int f^2/\rho^2\). The exponents \(\frac{d-1}d\) and \(\frac3d\) are right. A second proof is in Section 6.
*Uniform invertibility.* The compactness argument is complete: the limit \(v\) is symmetric, lies in the kernel of \(L_{\tau_*}\), and is excluded by the orthogonality to \(\zeta_\tau\). The last step uses that \(U^{p-1}\) decays also for \(p<2\).
*Reduction.* The contraction uses only that \(D^2J_m\) is Hölder continuous with exponent \(\nu=\min(1,\frac4d)\), uniformly in \(m\). At a minimum point of \(s\) in the interior the multiplier vanishes, because the bracket in l. 845–849 is \(-m\|\zeta_\tau\|_m^2+O(1)\).
*The coefficient.* \(\sigma_d=\frac14a-\frac12\int h\Psi=\frac{(d+5)a-db+2e}{24}\), and \(a\ge\frac b2\) (Heisenberg), \(e\ge\frac{d-1}4b\) (Hardy) give \(\sigma_d\ge\frac b{12}\). So \(c_d'=2\sqrt2\,\pi\sigma_d\ge\frac{c_d}{12}\).
*The error.* The action is known up to \(o(m^{-2})\): \(O(\varepsilon^{2+\nu})\) from Taylor's formula and \(o(\varepsilon^2)\) from Lemma 5.8. The comparison of \(s(\tau_m)\) with \(s(\sqrt2)\) needs no rate for \(\tau_m\to\sqrt2\). Multiplication by \(4\pi m\) gives \(o(1/m)\) in the mass.

**(b) Two-sided bound for \(d=2\) and every \(m\ge1\).** Correct. *Lower bound:* the substitution \(t=\frac32\rho^{2/3}\), \(h=\rho^{1/3}f\) gives \(3F^2<(D+\frac19H)K^3\), strictly, because \(h\) vanishes on a half-line. The variance argument gives \(K^3\le\frac{9\xi}{1+9\xi}HN^2\) with \(\xi=D/H\). The product is \(3F^2<DHN^2\), so \(\Lambda(\mu)>2\sqrt3\sqrt\mu\). The boundary terms vanish by (4.2). *Upper bound:* the trial function \(\operatorname{sech}(\sqrt3\,y)\) is admissible for all \(\mu\ge1\), since \(\alpha=\frac2{\sqrt3\sqrt\mu}<2\), and gives exactly \(2\sqrt3\sqrt\mu\,(1-\frac1{3\mu})^{-1}\).

**(c) Arithmetic lemma.** Correct in both cases. If \(C/q\) is rational, there are finitely many classes, each has a smallest positive representative, and \(\varepsilon_j>0\), \(\varepsilon_j\to0\) leaves only finitely many \(j\). If \(C/q\) is irrational, the set has upper density at most \(2\eta\) for every \(\eta>0\) by Weyl's theorem. In this case the set can be infinite, and the paper claims only density zero. The set \(\{2m/d\in\mathbb Z\}\) has density \(\gcd(d,2)/d>0\).

**(d) Positivity and smoothness.** Correct. Positivity: \(0\le R^-\le|\varphi|\) and the uniform Sobolev inequality exclude a small non-zero negative part, then the strong maximum principle applies. Smoothness: the lift \(v=|Y|^{-m}R\) to \(\mathbb R^{2m+2}\times\mathbb R^{d-2}\) turns the nonlinearity into \(|Y|^{4m/d}v^p\) with \(v>0\), and \(|Y|^{4m/d}\) is a polynomial exactly if \(2m/d\in\mathbb Z\). The decay of all derivatives by Harnack's inequality is uniform in the centre of the ball, because the potential \(R^{p-1}\) is bounded.

**(e) Two angular momenta.** Correct. \(M=8\pi^2b\,m_1m_2+8\pi^2\bar\sigma_d\bigl(\frac{m_1}{m_2}+\frac{m_2}{m_1}\bigr)+o(1)\) with \(\bar\sigma_d=\frac{(d+8)a-db+2e}{32}\ge\frac{3b}{32}\). The cross terms vanish by parity. The minimum of \(s_0\) at \((\sqrt2,\sqrt2)\) is unique by the inequality between the arithmetic and the geometric mean. The error \(o(1)\) is for a fixed direction \((a_1,a_2)\), and Corollary 6 uses it only in this way: \(t=a_1/a_2\) is chosen before \(j\to\infty\).

**(f) Solutions with a residual.** Correct for an arbitrary bound state \(W\), without any spectral assumption.
*Polynomial growth on the centre space.* The invariant form \(B\) has finitely many negative directions. The invariant non-positive subspace of maximal dimension (Pontryagin) exists by the theorem of Schauder and Tychonoff, and the block triangular form with respect to \(\mathsf M_0\subset\mathsf M_0^\perp\) gives growth of order at most \(2n_0\), and \(k_0=2n_0+1\) with the kernel. I checked in particular that the eigenvalues on \(\mathsf M_0\) are imaginary (l. 1795) and that the contour argument gives \(B(P_{\rm h}f,g)=B(f,P_{\rm h}g)\) with the right orientation. It would not be enough to know that the spectrum on the centre space is imaginary; polynomial growth is needed, and it is proved.
*Flatness.* The induction closes with \(\Lambda_0=4(2\beta)^{2\beta}+4C_3\Lambda_1^2a^{2\beta}\), and Taylor's formula with the optimal \(J\) gives \(\exp(-2c_1|t|^{-\gamma})\), \(\gamma=\frac1{2\beta-1}\).
*Fixed point.* The weight \(|y|\) costs one power (Lemma B.4). The choice \(\beta<\beta_W=1+\frac1{2(k_0+2)}\) gives \((1-\gamma)(k_0+2)<1\), so the second integral in Lemma B.5 is \(O(s^{-1}e^{-c_3s^\gamma})\), and the contraction factor is \(C/s_0\). The mild solution is a classical one, because \(w(s_0)\in H^3\) and \(F\in C(H^3)\).

---

## 5. Quoted theorems

The proofs of the numbered statements use only [Caz03], [CGNT08], [BM88] and textbook facts. All three sources are open, and I compared the statements.

| Source | Used in | Result |
|---|---|---|
| [Caz03] Theorem 4.4.6; Theorem 6.5.4 | l. 89, 301, 548; 574 | quoted correctly, used within the hypotheses |
| [Caz03] Theorem 8.1.1, Lemma 8.1.2; Theorems 8.1.4–8.1.6, Remark 8.1.15 | l. 249–253; 91, 1111 | correct; valid for complex bound states and all \(d\ge1\) |
| [Caz03] Proposition 2.2.3, Theorem 2.3.3, Proposition 1.7.1 | l. 999, 1086, 554 | correct |
| [CGNT08] Section 1, Lemma 2.1 | l. 586–588, 1212 | correct; all \(n\ge1\), \(1<p<p_{\max}\), applied with \(n=d-1\) and \(n=d-2\), where \(p\) is subcritical |
| [BM88] Proposition 6.8 | l. 1188 | correct; finite dimension |
| [LZ22] Theorem 2.2 | l. 1730 | correct; the paper does not depend on it, it proves the special case |
| [FG08b] Lemmas 12, 13, 17, Theorems 10, 24, Corollaries 16, 22; p. 2700 | l. 182, 195, 364, 513, 577, 979 | correct; the paper gives its own proofs of what it uses |
| [MPW12] Theorem 1.2 | l. 188 | correct; all \(1<p<\frac{N+2}{N-2}\), \(N\ge2\) |
| [Me90] Theorem, Remark 2, Corollary 3 | l. 191, 984 | correct; it is said that the case of non-radial states is only a remark there |
| Weyl; analytic Fredholm theorem; Schauder–Tychonoff; Harnack; Schauder estimates | Sections 3, 5, Appendices | standard, used within the hypotheses |

[MR05, Theorem 2] (l. 184, 1117) is used only for the discussion, not in a proof. It is quoted correctly: \(N=1\), or \(N\ge2\) under the Spectral Property, and \(\int Q^2\le\int|u_0|^2<\int Q^2+\alpha^*\). The Spectral Property that is proved in [FMR06] and [YRZ18] has the same operators and orthogonality conditions as the one in [MR05, p. 3] and a stronger conclusion, so l. 184 combines the three papers correctly.

---

## 6. Second derivations of the two most critical steps

### A. The uniform Sobolev inequality without slabs

*Claim.* For \(W=e^{im\theta}f(\rho,z)\in H^1(\mathbb R^d)\) with \(m\ge1\): \(\int|W|^{p+1}\le Cm^{-2/d}\|W\|_{H^1}^{2+4/d}\).

Because of \(\|W\|_{H^1}^2=2\pi m\|f\|_m^2\) and \(\int|W|^{p+1}=2\pi\int|f|^{p+1}\rho\,d\rho\,dz\) this is equivalent to Lemma 5.2.

*Proof.* Cover \(\mathbb R^d\) by unit cubes \(Q=Q'\times Q''\) with \(Q'\subset\mathbb R^2\). Let \(r=\operatorname{dist}(0,Q')\) and \(A=\{r\le\rho\le r+\sqrt2\}\supset Q'\). As \(|W|\) does not depend on \(\theta\), and \(Q'\) contains at most the fraction \(\frac C{1+r}\) of each circle in \(A\), we have \(\int_Q|W|^2\le\frac C{1+r}\int_{A\times Q''}|W|^2\). On \(A\) we have \(|W|^2\le\frac{\rho^2}{m^2}|\nabla W|^2\le\frac{C(1+r)^2}{m^2}|\nabla W|^2\). Hence
\[\int_Q|W|^2\le C\min\Bigl(\frac1{1+r},\frac{1+r}{m^2}\Bigr)\|W\|_{H^1}^2\le\frac Cm\|W\|_{H^1}^2 .\]
The Gagliardo–Nirenberg inequality on a unit cube is \(\int_Q|W|^{p+1}\le C\|W\|_{H^1(Q)}^2\|W\|_{L^2(Q)}^{4/d}\), since \(\frac{d(p-1)}2=2\). Summation over \(Q\) gives the claim. ∎

*Two angular momenta.* With \(X_i=(1+r_i)/m_i\) the same argument gives \(\int_Q|W|^2\le C\,\frac{\min(1,X_1^2,X_2^2)}{X_1X_2\,m_1m_2}\|W\|_{H^1}^2\le\frac C{m_1m_2}\|W\|_{H^1}^2\). With \(\|W\|_{H^1}^2=4\pi^2m_1m_2\|f\|_m^2\) this is Lemma A.2, with a constant that depends only on \(d\).

### B. The coefficients \(c_d'\) and \(\bar c_d'\) from Weinstein's quotient

This derivation does not use the parameter \(\tau\), the function \(s_0\) or a minimisation. Let
\[\mathcal Q(W)=\frac{\|\nabla W\|^2\,\|W\|^{4/d}}{\int|W|^{p+1}} .\]
\(\mathcal Q\) is invariant under \(W\mapsto\alpha W(\beta\,\cdot)\). By Lemma 2.1(b) \(D\log\mathcal Q(W)=\frac{2(d+2)}{d\int|W|^{p+1}}D\mathcal J(W)\) at a bound state. So bound states are critical points of \(\mathcal Q\), and \(M(W)=\bigl(\frac{d+2}d\mathcal Q(W)\bigr)^{d/2}\) there. For all \(f\) let \(\log M(f)\) be defined by this formula.

*The value at the approximate solution.* Take \(f_0=U(\rho-\sqrt2\,m,z)\) with a cut-off, and \(\rho=\sqrt2\,m(1+\delta x_1)\), \(\delta=\frac1{\sqrt2\,m}\). By parity and (G3), up to \(O(m^{-4})\) in the brackets,
\[\|W\|^2=2\sqrt2\,\pi m\,b,\quad\|\nabla W\|^2=2\sqrt2\,\pi m\,\frac{db}2\Bigl(1+\frac a{2dbm^2}\Bigr),\quad\int|W|^{p+1}=2\sqrt2\,\pi m\,\frac{(d+2)b}2 ,\]
so \(\log M(f_0)=\log(2\sqrt2\,\pi bm)+\frac a{4bm^2}+O(m^{-4})\).

*The correction.* The first variation is \(D\log\mathcal Q(f_0)\varphi=\frac{4\delta}{db}\int h\varphi+O(\delta^2)\|\varphi\|\) with \(h=-\partial_1U-x_1U\). On functions that are odd in \(x_1\) the second variation is \(\frac4{db}\langle L\varphi,\varphi\rangle\) with \(L=-\Delta+\frac32-pU^{p-1}\), up to \(o(1)\). The critical point is \(\varphi=-\delta\Psi\) with \(L\Psi=h\), and it changes \(\log\mathcal Q\) by \(-\frac{2\delta^2}{db}\int h\Psi=-\frac1{dbm^2}\int h\Psi\). Together
\[\log M(W_m)=\log(2\sqrt2\,\pi bm)+\frac1{bm^2}\Bigl[\frac a4-\frac12\int h\Psi\Bigr]+o(m^{-2}),\qquad M(W_m)=2\sqrt2\,\pi\Bigl(bm+\frac{\sigma_d}m\Bigr)+o\Bigl(\frac1m\Bigr).\]

*Why nothing else contributes.* Amplitude and dilation are exact invariances of \(\mathcal Q\). From \(s=s_0+O(\varepsilon^2)\) and \(s_0''(\sqrt2)>0\) one gets \(|\tau_m-\sqrt2|\le C\varepsilon\). So after a dilation \(\beta=1+O(\varepsilon)\) and a change of the amplitude \(R_m=f_0+\varphi\) with \(\|\varphi\|=O(\delta)\) and \(\varphi\perp\partial_1U\). Since \(\int h\,\partial_1U=-\frac b2+\frac b2=0\), the direction \(\partial_1U\) does not matter. The even part of \(\varphi\) is \(O(\delta^{1+\nu})\): on even functions the second variation is \(\frac4{db}\bigl[\langle L\psi,\psi\rangle+\frac8{db}\alpha\gamma-\frac{2d+4}{db}\gamma^2\bigr]\) with \(\alpha=\int U^p\psi\), \(\gamma=\int U\psi\), and its kernel is spanned by \(U\) alone. (With \(X=x\cdot\nabla U+\frac d2U\) one has \(LX=-3U\), \(LU=-\frac4dU^p\), \(\alpha(X)=\frac{3d}4b\), \(\gamma(X)=\frac b2\); inserting \(X\) in the kernel equation leaves \(\frac2dU^p-\frac{d+2}dU\ne0\).)

*Two angular momenta.* Now \(\omega=2\), \(\delta_i=\frac1{\sqrt2\,m_i}\), and
\[\|W\|^2=8\pi^2bm_1m_2,\quad\|\nabla W\|^2=4\pi^2m_1m_2\,db\Bigl(1+\frac a{2db}\sum_im_i^{-2}\Bigr),\quad\int|W|^{p+1}=4\pi^2m_1m_2(d+2)b .\]
The first variation is \(\frac4{db}\sum_i\delta_i\int h_i\varphi\), and the terms with \(i\ne l\) vanish by parity. So \(\log M=\log(8\pi^2bm_1m_2)+\frac1b\sum_im_i^{-2}\bigl[\frac a4-\frac12\int h_i\Psi_i\bigr]+o(j^{-2})\), and this is \(\bar\sigma_d=\frac{(d+8)a-db+2e}{32}\).

---

## 7. Numerical tests (evidence only)

**\(d=2\)** (collocation in \(\log\rho\), Newton's method; \(c_2=43.531185\), predicted \(c_2'=5.537815\), \(\|Q\|^2=11.700897\)):

| \(m\) | \(M_m\) | \((M_m-c_2m)\,m\) | \(M_m/\|Q\|^2\) |
|---|---|---|---|
| 1 | 48.29835 | | 4.1277 |
| 2 | 89.75207 | 5.3794 | 7.6705 |
| 3 | 132.42338 | 5.4895 | 11.3174 |
| 4 | 175.50422 | 5.5179 | 14.9992 |
| 5 | 218.76146 | 5.5277 | 18.6961 |
| 6 | 262.10909 | 5.5319 | 22.4008 |
| 10 | 435.86548 | 5.5363 | |
| 20 | 870.90057 | 5.5375 | |
| 40 | 1741.38583 | 5.5377 | |

Both bounds of Theorem 2 hold in all cases (\(m=1\): \(43.531<48.298<65.297\)). The computed value for \(m=4\) is close to, but not equal to, \(15\|Q\|^2\). The table shows that the values 4.12 and 7.65 of [FG08a] are slightly too low; the paper says that they have no error bounds.

* **\(d=3\)** (Newton's method in \((\rho,|z|)\); \(c_3=228.12099\), predicted \(c_3'=28.9072\)): \((M_m-c_3m)m=28.788,\,28.878,\,28.908,\,28.911,\,28.910\) for \(m=3,4,6,10,16\).
* **\(d=4\)**, one momentum (predicted \(180.137\)): \(179.94,\,180.18,\,180.04\) for \(m=3,4,6\).
* **\(d=4\)**, two momenta, \(M-\bar c_4m_1m_2\) against the prediction: \((10,10)\): 1241.77 and 1240.44; \((8,16)\): 1552.30 and 1550.55; \((12,24)\): 1549.96 and 1550.55; \((10,30)\): 2067.66 and 2067.39.
* **Sign of the coefficients.** \(\sigma_d/b=0.1272,\,0.1267,\,0.1264,\,0.1261\) for \(d=2,\dots,5\) (bound \(\frac1{12}=0.0833\)); \(\bar\sigma_d/b=0.1267,\,0.1265,\,0.1263\) for \(d=4,5,6\) (bound \(\frac3{32}=0.0938\)). Remark 5.9 agrees to 8 digits.
* **Proposition 4.3** on 20000 random functions: the largest value of \(3F^2/(DHN^2)\) was \(0.992\).
* **Computer algebra:** the identity of Lemma 2.2 (\(d=1,2\)) and \(L\Psi=h\) for general \(d\) (Lemmas 5.7 and A.7) have residual \(0\).

---

## 8. Literature, credit and strength of the sentences

**Is it said clearly enough what was known?** Yes. The abstract (l. 73) and Section 1.4 (l. 191, 193) say that it is classical that excited states give larger concentrated masses, and that approximate values far from integer multiples have been in print since 2005. The claim of novelty (l. 201) is restricted to the *proof*, to the second term, and to the two-sided bound. l. 317 says that there is no proof that \(c_d/\|Q\|^2\) is not an integer.

**Is it said clearly enough that the solutions are special?** Yes: in the abstract (l. 73), in l. 182 ("they must be expected to be unstable", "We say nothing about the masses that are concentrated by stable or generic blow-up"), and in l. 577 for the open set within the class.

**Is any sentence stronger than the theorem behind it?** One: l. 150 (F1). The abstract, the title, Corollary 3, l. 142, l. 170 and l. 1602 are in agreement with the theorems.

**Is the credit fair?** Yes, except for F2. F4, F7, F10 and F14 are small additions.

**Quotations.** I compared these with the sources, at the places cited, and found them correct: [BRZ24, p. 3], [RSZ24, pp. 519–520] ([open copy](https://www.sfb1283.uni-bielefeld.de/preprints/sfb21055.pdf)), [RSZ21, p. 4 and Theorem 1.4], [CSZ24, p. 2], [BW97, p. 198, Theorem 1], [MR05, p. 5, Theorem 2 and p. 7] (the preprint named in F11), [Ra04, pp. 11–12], [Col05, p. 5], [MaR18, pp. 3, 5], [CLC11, p. 2, Theorem 1], [FMR06, Theorem 2], [YRZ18, Theorem 1.1], [KwKw26, Theorems 1.1, 1.2], [Zh26, pp. 3, 4], [Mi07, Theorems 1, 2, p. 2], [Me90, pp. 224–227], [Caz03, Remark 6.7.3], [FG08a, Table I], [AMP07, Figure 1], [FGW05, p. 194, Section 5.3], [IW95, p. 1], [CGNT08, p. 31], [PW02, Appendix A], [SZ11, abstract, Theorem 1.1, pp. 5, 6], [FG08b, p. 2700, p. 2707, (22)], [MMM09, Theorem 1.1], [DA03, Theorem 5.1], [BV03, Theorem 2] (here I saw only extracts: the abstract, the introduction and the statements of Theorems 1–3), [CS10, Theorem 1.1], [FS18, Theorem 1.2], [SW16, Theorems 1.1, 1.2], [KrS09, Theorem 1.3], [KK19, Theorem 1.1], [TY02, Theorem 1.1], [HZ26, Lemma 10.9]. I read [Me90], [DA03], [CS10], [MPW12], [FS18] and [AMN02] only as extracted text of the open copies. The step from Mizumachi's bounds to \(M_m=8\sqrt3\,\pi m+O(1/m)\) in l. 195 is correct.

**Search for earlier results** (open sources, 30 December 2026). I found no text with a proof that the mass of some bound state is not an integer multiple of \(\|Q\|^2\), none with the second term of the mass, and none with blow-up at the rate \(1/|t|\) around an excited state with a non-zero residual.

**Sources that I could not open.**
* [Bo00]: only the abstract, the review and the list of references are open. The paper says itself that only two pages were seen, and that it cannot say whether the formula \(k\|Q\|^2\) is there. So the attribution of the question to Bourgain rests on [BRZ24] and [RSZ24], as the paper says in l. 97.
* P.-L. Lions (1986): only the summary (F14). The paper says that it has not seen this article.
* Benci–D'Aprile (2002): only two reviews (F10).

---

## 9. Comparison with the older notes and audits

All formulas and constants of the paper agree with `RESULT.md` and `NOTE-TWO-FURTHER-THEOREMS.md`. The findings of `AUDIT.md` and of `AUDIT-TWO-FURTHER-THEOREMS.md` are carried out in the paper. In particular, the reference to a remark of Merle is replaced by the proof of Lemma 6.1, and the statement on the literature that the first audit called outdated is replaced (l. 184). The sentence of the Provenance that the first audit "found no error and no gap" is a fair report of that audit. F1 is new: `CORRECTIONS.md` (item O1) proves only the statement on limit values and then calls them "concentrated masses", and l. 150 has taken over this word. F2 is new as well. The second derivations in Section 6 differ from those of the older audits and give the same results.

---

## 10. Limits of this audit

* The verdicts rest on my own derivations by hand, supported by computer algebra for some identities. Nothing was formalised.
* The numerical values are not rigorous and are not used in any argument.
* Statements about priority ("as far as we know") can only be checked against open sources.
* I did not check the proofs in the two preprints [KwKw26] and [Zh26]. The paper says that it has not checked them either, and it does not use them.
