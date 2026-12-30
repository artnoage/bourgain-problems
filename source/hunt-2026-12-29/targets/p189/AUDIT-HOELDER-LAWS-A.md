*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-HOELDER-LAWS.md` (Sections 1 and 2, and the statements about the linear operator in Sections 0 and 6). The findings are corrected in the published version. sha256 of the original report: cc934942cc0c7daeae7a58cfde95d759459e133e580216432f3466c09c29bc23.*

# Audit of `RESULT-HOELDER-LAWS.md`, part A: the linear operator

Object: `RESULT-HOELDER-LAWS.md` in its first version, 71014 bytes, sha256 bc5da03adc1666c1abfd6d08e4f4ab0217c50149bfaec64676635a3b64692ec9.
My part: Sections 1 and 2 (Lemmas 1 and 2, Propositions 1 and 2), the statements about the linear operator in Sections 0 and 6, and the later uses of Sections 1 and 2.
Date: 30 December 2026.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 1 | VALID |
| Proposition 2 | VALID |
| Consequences (1.3), (1.4), simple spectrum | VALID |
| Proposition 1(a), with (2.1) and (2.3) | VALID |
| Lemma 2, with (2.4) = [E, Lemma 1(a)] | VALID |
| Proposition 1(b) | VALID |
| Later uses of Sections 1 and 2 (in Sections 3, 4, 5) | VALID |
| Statements about the linear operator in Sections 0 and 6 | VALID WITH MINOR FIXES |
| **The part as a whole** | **VALID WITH MINOR FIXES** |

The fixes concern sentences about the literature. No proof, no constant and no statement of a lemma or proposition has to be changed. I went through Sections 1 and 2 line by line three times and found no gap.

## 2. Findings

**F1 (minor, should be corrected). Section 0, paragraph after the Hypotheses.** The text says that for \(D\ge2\) and distributions with point masses localization at all energies is known "only in special cases: Imbrie ...". This list is incomplete. The abstract of Carmona, Klein and Martinelli, *Anderson localization for Bernoulli and other singular potentials*, Comm. Math. Phys. 108 (1987) 41–66, says: "In dimensions greater than one we prove localization at high disorder for potentials with Hölder continuous distributions and for bounded potentials whose distribution is a convex combination of a Hölder continuous distribution with high disorder and an arbitrary distribution." The arbitrary part may have point masses. I read only the abstract (Springer page). The text was not accessible to me, so I cannot give the number of the theorem or its exact conditions. The companion [E] already quotes Theorems 2.1 and 4.1 of this paper. Corrected text:

> For \(D\ge2\) and distributions with point masses localization at all energies is known, as far as I know, only in special cases. Carmona, Klein and Martinelli [CKM, abstract] treat, at high disorder, bounded potentials whose distribution is a convex combination of a Hölder continuous and an arbitrary distribution. Imbrie [Imb, Theorem 1.2] treats the uniform distribution on \(n\) equidistant values, for large \(n\) and small hopping; the probabilities there are bounded only by powers of the distance, and this is not sufficient for (LOC').

[CKM] has to be added to the references.

**F2 (precision, optional). Section 6.2, on [B13, Corollary 2].** The text says that a bound for the spacing follows "with the same covering". The corollary is stated for an interval \(\Omega\) with \(|\Omega|>C_1\log(2+1/|I|)\), and its derivation uses \(\|v_j\|_\infty\). So the covering gives a spacing bound for bounded potentials and for \(\delta\) that is not exponentially small in \(|\Omega|\). Suggested addition after "for every \(\alpha>0\)": "(for bounded potentials, and for intervals \(I\) that are not exponentially small in the length of the box)".

**F3 (credits, optional). Section 6.2.**
- For Hölder continuous distributions with \(\alpha<1\) the average over one site in Lemma 1 is older than Combes–Hislop–Klopp: it is [CKM, Theorem 6.2], with a factor \(C(1-\alpha)^{-1}\), according to [CGK, text after (2.2)].
- Localization for Hölder continuous distributions at high disorder in \(D\ge2\) is also in [CKM] (abstract).
- "The exceptional energies of a box form a small number of short intervals" is [Chu, Theorem 7.1(A)], with fewer than \(3N^2\) intervals. The text quotes only Theorems 6.1 and 6.2 of that paper.

**F4 (cosmetic). Section 0, Normalisation.** For \(\varepsilon<0\) the new distribution is that of \(V_x/|\varepsilon|\), not of \(V_x/\varepsilon\).

**F5 (cosmetic). References.** The date of [KM] v2 (13 September 2005) is missing. [B13] has appeared in Lecture Notes in Math. 2116 (2014) 71–83 (seen in a reference list, not opened).

**Remark (no change needed).** "The orders \(N^2\) and \(\delta^\alpha\) cannot be improved, as the case \(\varepsilon=0\) shows" is correct as a statement that is uniform in \(\varepsilon\). For \(D=1\), fixed \(\varepsilon\ne0\) and bounded potentials, [B13, Proposition 4] with the covering gives about \(N^2\delta+N\log^2(N+\frac1\delta)\,\delta^\alpha\), which is better for large \(N\).

## 3. Special questions

**(a) Lemma 1 and Proposition 2.**
- *Averages.* The average over \(V_x\) uses no density. The line is covered by intervals of length \(2\delta\) and mass at most \(S_\varrho(2\delta)\). The supremum of the integrand is \(2/\tau\) on the central interval and \(2\tau/((2n-1)^2+\tau^2)\) on the two intervals with number \(\pm n\). With \(\sum_{n\ge1}((2n-1)^2+\tau^2)^{-1}=\frac{\pi}{4\tau}\tanh\frac{\pi\tau}2\) one gets \(\frac2\tau+\pi\tanh\frac{\pi\tau}2\le2+\pi\) for \(\tau\ge1\).
- *Close eigenvalues.* If \(E_1\le E_2\le E_1+\delta\), counted with multiplicity, then interlacing gives for every \(x\) an eigenvalue of the minor in \([E_1,E_2]\). So \(X\ge\sum_x(\varphi_1(x)^2+\varphi_2(x)^2)=2\). The bound is \(\frac{2+\pi}2N(N-1)S_\varrho(2\delta)\le3N^2S_\varrho(2\delta)\).
- *Exponent and power of \(|\Lambda|\).* Both are correct, and (1.3) has the right constants: \((2+\pi)2^\alpha\le10.3\le11\) and \(3\cdot2^\alpha\le6\).
- *Point masses.* The statement is true for every law, never false. It is empty exactly when \(3N^2S_\varrho(2\delta)\ge1\), for example if there is an atom of mass at least \(1/(3N^2)\). For small atoms it has content: for the uniform law on \(n\gg N^2\) equidistant points and \(\varepsilon=0\) the probability of a double eigenvalue is about \(N^2/(2n)\), and the bound for small \(\delta\) is \(3N^2/n\).
- *Measurability.* The events are semialgebraic, and the sets used with Fubini's theorem are semialgebraic jointly in \((V,e)\). This is sufficient.

**(b) Proposition 1(a).** \(K(\varsigma)\le2(2^\alpha C_1)^{1/2}\) holds with a supremum over all real \(a\), so neither the energy nor the size of \(V\) plays a role. In (2.3) only the factor \(1/(V_x-a)\) contains \(V_x\), and no decoupling is needed. The induction is over \(|\Lambda|\) and covers all finite sets. \(q^2=16D^22^\alpha C_1\le32D^2C_1<1\) for every \(\alpha\le1\), so the condition \(C_1<\frac1{32D^2}\) is right. The passage from the Green function to eigenvectors uses only (1.3) and (2.2), and no density.

**(c) Proposition 1(b).**
- [E, Lemma 1(a)] is quoted exactly. It needs only that \(\varrho\) is not concentrated in one point: no moment, no compact support, no density. It is uniform in \(e\in\mathbb R\), because \(\|Q_eQ_{e'}\|\) does not depend on \(e,e'\). I re-proved it (derivation D).
- Lemma 2: the recursion for \(Z_i\), the columns of \(A_{[2,n]}\), (2.5), (2.5a), (2.5b), the base cases \(n=0,1\) and the constants \(C,C',K_0\) are correct.
- Punctured intervals are treated correctly: \(H_B\) is a direct sum over the maximal intervals of \(B\).
- All constants depend only on \(\varepsilon\) and \(\varrho\) (with a fixed choice of \(\alpha,C_\varrho\) in (H)).

**(d) The form of (LOC').** The implication (2.6) is deterministic and holds for every normalised eigenvector, also inside a multiple eigenspace. So the event contains all eigenvectors at once. Simplicity of the spectrum is not used for (LOC'). It is true under (H) by (1.3), almost surely for all finite \(\Lambda\) at once, and it is used later (numbering of the \(\varphi_i\), "regular" in Section 4).

**(e) Attributions.** See Section 5. All quoted numbers and hypotheses are right, apart from F1 to F3. What is claimed to be new about the linear operator is modest and fair. Several short searches found no spacing bound for \(\alpha\le\frac12\) and \(D\ge2\). The remark that [CGK, (4.3)] with an early sum over the covering gives the same bound is correct (derivation C).

**(f) Numerics.** See Section 6. No contradiction.

**Constants and hidden assumptions.** The order of the choices in Section 2 is \(\alpha,C_1\); \(\varsigma\); \(K(\varsigma),q_0\); \(\eta\); \(C,C',K_0,\beta\); \(C_3,C_4\); \(g\); \(d_*\); \(C_{\rm loc}\). Each constant depends only on earlier ones and on \(D\). I recomputed the exponents \(\frac{23}{24},\frac{17}{24},\frac1{16},\frac1{32},\frac1{64}\), the constant \(C_4=5K_0+44C_1\) and the count \(|B|^2+|B|\) in (ii). There is no unstated genericity or smallness assumption. I tried to break the statements with \(N=2\), \(\varepsilon=0\), atoms, multiple eigenvalues, sets \(B\) without a point at distance \(L\) from \(x\), sets \(B\) that split into several intervals, unbounded \(V\), and energies far outside the spectrum. All statements survive.

**Later uses.** (E1), (E2), (E4), (E5) in Section 3, (G1), (4.3) and "regular" in Section 4, and (G), (L) in Section 5 use (1.3), (1.4) and (LOC') exactly as they are proved, with the right number of sets and pairs. (E5) uses punctured boxes, which (LOC') includes. (T) enters only in (E0). The companion statements quoted in my part ([G, Proposition 1(b)] with \(\frac1{64D^2}\), [E, Propositions A and B], [E, Sections 9.1 and 9.3]) are quoted correctly.

## 4. Second derivations

I regard the step from one energy to all energies (2.4 to 2.6) as the most critical one. Derivation A replaces 2.5 and 2.6. B, C and D are second proofs of the other main steps.

**A. From (2.2) to all eigenvectors.** The second box is tested only at finitely many energies that depend on the first box. This idea is not new; see [E, Section 9.3], which refers to Jitomirskaya and Zhu for dimension one. Let \(\varepsilon=1\), let \(B,B',L,N_L,\mathsf S_B,\mathsf S_{B'},C_3\) be as in the text, and

\[ \tau=e^{-\beta L/12},\quad\kappa=e^{-\beta L/4},\quad\kappa'=2(\kappa/\tau)^{1/2}=2e^{-\beta L/12},\quad\kappa_1=\tfrac14\kappa^2\tau=\tfrac14e^{-\frac7{12}\beta L}. \]

By (2.2) and Chebyshev's inequality, for every fixed \(e\), \(\mathbb P(\exists w:|G_{B'}(y,w;e)|>\frac\tau2)\le p_*:=\sqrt2N_LK_0e^{-\frac{23}{24}\beta L}\), and the same for \(B\) and \(x\). Let \(e\in\mathsf S_B\cap\mathsf S_{B'}\), and let \(d,d'\) be its distances from \(\sigma(H_B),\sigma(H_{B'})\).

1. \(d,d'\le\kappa'\). Then the two spectra have distance at most \(2\kappa'\). By (1.4) the probability is at most \(11C_1N_L^2(4e^{-\beta L/12})^\alpha\le44C_1N_L^2e^{-\alpha\beta L/12}\).
2. \(d\le\kappa\) and \(d'>\kappa'\), or the reverse. Take \(E\in\sigma(H_B)\) with \(|E-e|\le\kappa\le\kappa'/2\). By the resolvent identity \(|G_{B'}(y,w;e)-G_{B'}(y,w;E)|\le\kappa/(\kappa'\cdot\frac{\kappa'}2)=\frac\tau2\). So \(|G_{B'}(y,w;E)|>\frac\tau2\) for some \(w\), at one of at most \(N_L\) energies that are independent of the variables in \(B'\). Both orders together have probability at most \(2N_Lp_*\).
3. Otherwise \(d,d'>\kappa\) (if \(d\le\kappa\), then \(d\le\kappa'\), and case 1 or 2 holds; the same for \(d'\)). By (iii) \(e=E+s\) with \(E\in\sigma(H_B)\), \(|s|<C_3\). Round \(s\) towards 0 to a multiple \(s'\) of \(\kappa_1\), and let \(e'=E+s'\). Then \(|e-e'|\le\kappa_1\le\frac\kappa4\), so \(\operatorname{dist}(e',\sigma(H_{B'}))>\frac\kappa2\), and the Green functions at \(e\) and \(e'\) differ by at most \(\kappa_1/(\kappa\cdot\frac\kappa2)=\frac\tau2\). So \(|G_{B'}(y,w;e')|>\frac\tau2\) for some \(w\), at one of at most \(N_L(2C_3/\kappa_1+1)\) energies that are independent of the variables in \(B'\).

Together \(\mathbb P(\mathsf S_B\cap\mathsf S_{B'}\ne\emptyset)\le C_5N_L^2e^{-\alpha\beta L/12}\) with \(C_5=44C_1+\sqrt2K_0(8C_3+3)\). With (2.6) this proves (LOC') for all finite \(\Lambda\), without the factor \(|\Lambda|^2\), for every \(g\le1\) with \(g<\alpha\beta/24\). It needs no Fubini argument, no count of intervals (ii) and no sum over \(j\), and it confirms Proposition 1 independently of (2.7) and (2.8).

**B. Lemma 2 without a recursion.** Let \(A=A_{[1,n]}(e)\), \(n\ge2\). Then \(Ae_1=Z_1=(y_n,y_{n-1})^T\) and \(Ae_2=-Z_2\). Let \(R_1=\|A\|/\|Z_1\|\le1+\|Z_2\|/\|Z_1\|\) and \(R_2=\|Z_1\|/|y_n|\le1+|y_{n-1}|/|y_n|\). By (2.5), averaged over \(V_1\) for \(R_1\) and over \(V_n\) for \(R_2\), \(\mathbb ER_i^\varsigma\le1+K\). Since \(|y_n|^{-1}=R_1R_2\|A\|^{-1}\), Hölder's inequality with exponents \((3,3,3)\), Jensen's inequality and (2.4) give

\[ \mathbb E|y_n|^{-\varsigma/3}\le(1+K)^{2/3}q_0^{\varsigma\lfloor n/2\rfloor/3}. \]

The average over \(V_x\), as in the text, then gives (2.2) with \(\varsigma/3\) in place of \(\varsigma\) and a smaller \(\beta\). This is sufficient for 2.4 to 2.6 and for A.

**C. Proposition 2 from [CGK].** Let \(I_j=[j\delta,(j+2)\delta]\) and \(N_j=\operatorname{tr}1_{I_j}(H_\Lambda)\). If two eigenvalues have distance at most \(\delta\), then \(N_j\ge2\) for some \(j\). By interlacing \(N_j-1\le N_j^{(x)}\), the same number with \(V_x\) replaced by an independent copy. Lemma 1 for the average over \(V_x\) gives \(\mathbb EN_j(N_j-1)\le(2+\pi)S_\varrho(2\delta)\,N\,\mathbb EN_j\). As \(\sum_jN_j\le3N\), the probability is at most \(\frac12\sum_j\mathbb EN_j(N_j-1)\le\frac32(2+\pi)N^2S_\varrho(2\delta)\), for every law.

**D. (2.4) for every law that is not concentrated in one point.** Let \((\pi(h)f)(u)=\|h^{-1}u\|^{-1}f(h^{-1}u/\|h^{-1}u\|)\), a unitary representation of \(SL_2(\mathbb R)\) on \(L^2(S^1)\). With

\[ U_t=\begin{pmatrix}1&t\\0&1\end{pmatrix},\qquad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix} \]

we have \(A_e(v)=U_{e-v}J\). Let \(M=\int\pi(U_{-v})d\varrho(v)\). It commutes with all \(\pi(U_t)\). So \(Q_e:=\mathbb E\pi(A_e(V_0))=\pi(U_e)M\pi(J)\), and \(\|Q_eQ_{e'}\|=\|M\pi(J)M\|=:q_0\) for all \(e,e'\).

*Proof of \(q_0<1\).* Otherwise there are unit vectors \(f_n\) such that \(h_n=Mf_n\) satisfies \(\|M\pi(J)h_n\|\to1\), and then \(\|h_n\|\to1\). We use twice the following fact.

(*) If \(\|f_n\|\le1\) and \(\|Mf_n\|\to1\), then every weak limit of the measures \(|f_n|^2du\) is carried by \(\{\pm e_1\}\). Indeed \(\iint\|\pi(U_{-v})f_n-\pi(U_{-v'})f_n\|^2d\varrho\,d\varrho=2\|f_n\|^2-2\|Mf_n\|^2\to0\). As \(\varrho\) is not concentrated in one point, there are \(v\ne v'\) such that, for a subsequence, \(\|f_n-\pi(U_{v-v'})f_n\|\to0\). So the limit is invariant under \(U_{v-v'}\), and a probability measure on \(S^1\) that is invariant under \(U_t\), \(t\ne0\), is carried by the fixed points \(\pm e_1\).

Pass to subsequences such that the measures converge. By (*) the limit for \(f_n\) is carried by \(\{\pm e_1\}\). The same is true for \(h_n\), because \(\int\|h_n-\pi(U_{-v})f_n\|^2d\varrho(v)=\|f_n\|^2-\|h_n\|^2\to0\) and \(U_{-v}\) fixes \(\pm e_1\). So the limit for \(\pi(J)h_n\) is carried by \(\{\pm e_2\}\). But by (*), applied to \(\pi(J)h_n\), it is carried by \(\{\pm e_1\}\). This is a contradiction.

*End.* \(\langle1,\pi(h)1\rangle=\int\|h^{-1}u\|^{-1}du\ge2\pi/\|h\|\) for \(h\in SL_2(\mathbb R)\). So \(2\pi\,\mathbb E\|A_I(e)\|^{-1}\le\langle1,Q_e^n1\rangle\le2\pi q_0^{\lfloor n/2\rfloor}\).

## 5. Sources

The 16 arXiv papers that are quoted for the linear operator were opened in the quoted versions, at the quoted places.

| Source | Checked | Result |
|---|---|---|
| [ASFH] | Theorem 1.1, Corollary (1.12), Lemmas 2.1, B.1 | as quoted: Hölder laws, all regions, constants independent of the energy |
| [Sch] | (3.4)–(3.8) | as quoted, no decoupling |
| [Stolz] | Section 4 | as quoted: bounded density, compact support, decoupling lemma |
| [ESS] | Theorems 1.1, 4.2 | as quoted: bounded interval, only the bound for the Green functions is used |
| [ETV], [Chu] | Proposition 7.1; Theorems 6.1, 6.2, 7.1 | as quoted, bounded intervals; see F3 |
| [HSS] | Theorem 4.1 | as quoted: bounded density with compact support, uniform in the energy; it names Minami's appendix |
| [CGK] | (2.2), (2.4), Theorem 2.1, (4.3), Theorem 3.1, (A.9)–(A.11) | as quoted; see F3 for the credit to [CKM] |
| [KM], [EK1] | Lemma 2; Lemma B.1 | as quoted: bounded density; \(\alpha\in(\frac12,1]\) |
| [EK2] | p. 2 | as quoted: restriction \(\alpha>\frac12\) |
| [B13] | Corollary 2, Proposition 4 | exponent \(1+\alpha\) as quoted; see F2 |
| [Imb] | Theorems 1.2, 1.3 | as quoted: probabilities bounded by powers of the distance |
| [AW1], [AW2] | Lemma B.1; Theorem B.1 | as quoted |
| [NTV] | Theorem 2.6, Section 4 | as quoted |
| Preprint on Bernoulli potentials in high dimension (via [E, 9.1]) | abstract page | "claims the opposite" is a fair description |

[AM] and [Min] are quoted second hand, and the text says so. I did not open them, nor the text of [CKM]: Project Euclid refused automated access, and I did not try to get around this.

## 6. Numerical tests (evidence only, no proof)

Laws: Cantor (\(\alpha=0.631\) and \(\alpha=\frac13\)), Gauss, Cauchy, \(U^2\) with uniform \(U\) (\(\alpha=\frac12\)), Gauss with an atom of mass 0.01. Scripts and outputs are in `checks/hoelder-laws-audit-a`.

- **Proposition 2.** In 432 cases (\(D=1,2,3\), 2 to 36 points, \(\varepsilon=0,\,0.1,\,1,\,10\)) \(\mathbb P(\text{gap}\le\delta)/(3N^2S_\varrho(2\delta))\) is at most 0.16. At \(\varepsilon=0\) this ratio stays between 0.058 and 0.157 for the Cantor law (\(\alpha=0.631\)) and the Gaussian law, while \(N\) runs from 2 to 36 and the bound from 1 to 0.01. This agrees with the remark that the orders \(N^2\) and \(\delta^\alpha\) are right at \(\varepsilon=0\). A search over general symmetric matrices of size 2 to 4 and laws on \(n\) points (15360 cases, all configurations enumerated) found no violation.
- **Lemma 1.** The average divided by \(S_\varrho(2\delta)\) is at most 1.11 (bound 5.14). In 7765 samples with a gap at most \(\delta\) always \(X\ge2\); the smallest value was 2.0002.
- **Proposition 1(a) at the border \(C_1\approx\frac1{32D^2}\)**, for \(D=2,3\), boxes and punctured boxes, and energies up to 100 times the scale: \(\mathbb E|G_\Lambda(x,y;e)|^\varsigma\le Kq^{|x-y|_1}\) holds everywhere, for \(|x-y|_1\ge2\) with a factor of more than 10 to spare. At \(x=y\) the bound is nearly attained. A first run gave a few values slightly above \(K\) at \(x=y\) for \(\alpha=1\); the reason is the infinite variance of \(|G|^{1/2}\), and with a truncation and more samples this disappeared.
- **Proposition 1(b).** The suprema over \(|e|\le10^4\) of \(\mathbb E\|A_{[1,n]}(e)\|^{-1}\) and \(\mathbb E|G_{[1,n]}(1,n;e)|^{\alpha/2}\) decrease exponentially for \(n\le64\) for all laws without atoms. Truncated matrices give \(q_0\approx0.905\) (Gauss), 0.889 (Cantor, scale 3) and 0.689 (Cauchy), the same for different pairs \(e,e'\), while \(\|Q_0\|\approx1\). So one step does not contract, and two steps are needed. With these values of \(q_0\) (2.4) holds for all \(n\) that were tested.
- **The sets \(\mathsf S_B\)** with exact rational polynomials and certified roots (\(D=1\), \(L\le12\); \(D=2\), \(L\le2\)): (ii) and (iii) hold in all samples. The case analysis of derivation A was tested at 232844 energies in \(\mathsf S_B\cap\mathsf S_{B'}\) without a failure; all three cases occurred.
- **Exact checks** (rational or symbolic): (1.1), (2.3), the entries of the transfer matrices, the corner element, and Cramer's rule inside an interval.
- **Eigenvectors, \(D=2\)**, 9×9 box, large disorder, \(g=0.5\): \(\mathbb P(\max_\varphi|\varphi(x)\varphi(y)|>e^{-gd})\), \(d=|x-y|\), falls from \(d=2\) to \(d=8\) for the Cantor, Gaussian and Cauchy laws.
- **Eigenvectors, \(D=1\), \(\varepsilon=1\).** For small \(g\) the same probability first rises and then falls:

| Law, \(g\) | \(d=80\) | 120 | 200 | 320 | 480 |
|---|---|---|---|---|---|
| Cantor (scale 3), 0.05 | 0.00072 | 0.00052 | 0.00011 | 0 | 0 |
| Gauss, 0.05 | 0.0030 | 0.0056 | 0.0035 | 0.0010 | 0 |
| \(U^2\) (scale 3), 0.05 | 0.0065 | 0.0170 | 0.0175 | 0.0079 | 0.0020 |

For the Cauchy law and \(g=0.1\) it is at most 0.0003, and no such event was seen from \(d=80\) on. For \(g=0.2\) and the three laws of the table it is above 0.999 at \(d=120\), so \(g\) has to be small.

## 7. What I did not check

- The nonlinear parts, Lemmas 3 to 5 and Proposition 3, except where they use statements of my part.
- The texts of [AM], [Min] and [CKM] (see Section 5).
- Completeness of the literature on eigenvalue spacing beyond several short searches.
