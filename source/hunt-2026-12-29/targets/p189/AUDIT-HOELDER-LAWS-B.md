*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-HOELDER-LAWS.md` (Sections 0 and 3 to 6). The findings are corrected in the published version. sha256 of the original report: fa1bba31abc1d7ce207ade8649f3869c5d4182518d2c3c448f73b46d52788f0f.*

# Audit of `RESULT-HOELDER-LAWS.md`, part B: Section 0, Sections 3 to 6

Object: `RESULT-HOELDER-LAWS.md` in its first version, 71014 bytes, 419 lines, sha256 `bc5da03adc1666c1abfd6d08e4f4ab0217c50149bfaec64676635a3b64692ec9` (checked). Line numbers below refer to this file, or to the files [G] = RESULT-GENERAL.md (sha256 `55a4c2e6…930e`) and [M] = RESULT-SECOND-MOMENT.md (sha256 `8ff17319…9842`) as they were supplied with it.

Date: 30 December 2026. This audit was made by an AI agent. No human has checked it. I did not open the reports of other referees.

Propositions 1 and 2, with (1.3) and (1.4), are taken as given (referee A). Everything below is conditional on them.

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap and no error in the mathematics. All findings are about wording and credits, in Sections 6.1 and 6.3, plus three trivial or optional remarks.

| Item | Verdict |
|---|---|
| Section 0: solutions, statements of the theorems, table, comparison with the companion notes | VALID |
| Lemma 3 | VALID (one trivial remark, finding 4) |
| Lemma 4 | VALID |
| Lemma 5, with [G, Lemmas 2 and 5] for unbounded potentials | VALID |
| Proposition 3 | VALID |
| Theorem 1, with [G, Sections 5 to 7] | VALID |
| Theorem 2, that is [M, Theorems 1 and 2, Corollaries 1 and 2] for the new \(v_c\), with [M, Proposition 1, Lemmas 1 and 2] | VALID |
| Section 6.1 | VALID WITH MINOR FIXES (findings 1 and 3) |
| Section 6.2 | VALID (one optional addition, finding 6) |
| Section 6.3 | VALID WITH MINOR FIXES (finding 2) |

## 2. Findings

**Finding 1. Section 6.1, first point under "Not settled" (line 376). Minor, wording.**

Text: "the same remarks as in [G, Section 9.2] and [M, Section 7] apply." Some of these remarks do not carry over.

(i) [G, 9.2] says that for data with large nonlinear energy conservation of energy keeps \(M(t)\) away from 0 ([KKFA]). The formula there contains the bound \(B\) of \(|V_x|\). If \(V\) is unbounded in both directions (Gaussian, Cauchy), \(\langle u,Vu\rangle\) is not controlled by \(\nu\), and the argument gives no bound for all times. It survives for laws that are bounded on one side. Let \(\mathcal H\) be the energy as in [G, 9.2] and let \(u(0)\) have finite support.

- If \(V_x\le B_+\) and \(\lambda>0\), then \(M(t)^p\ge(p+1)\bigl(\mathcal H-(2D|\varepsilon|+B_+)\nu\bigr)/(\lambda\nu)\).
- If \(V_x\ge-B_-\) and \(\lambda<0\), then \(M(t)^p\ge(p+1)\bigl(-\mathcal H-(2D|\varepsilon|+B_-)\nu\bigr)/(|\lambda|\nu)\).

Proof for unbounded \(V\): replace \(V\) by \(\max(V,-n)\), respectively \(\min(V,n)\); use conservation of energy for the solution \(u_n\) with this bounded potential; for large \(n\) the energy of \(u(0)\) does not change; \(u_n\to u\) in \(C([-T,T];\ell^2)\), so the maxima converge. Example: exponential law, \(\lambda<0\), \(u(0)=\sqrt\nu\,\delta_0\), \(|\lambda|\nu^p>(p+1)(V_0+2D|\varepsilon|)\).

(ii) [M, 7.1, third point] lists "potentials with unbounded support (except Theorem 3) or without a density" as not settled, and [G, 9.2] says that they are not treated. This note settles these cases under (H), (T) and (LOC'). [M, 7.2] assumes \(|V_x|\le B\).

*Corrected text:* "Whether \(M(t)\) stays away from 0, and whether \(\mathcal D(t)=o(t)\) for all data with finite second moment (for \(D=1\) and \(\mathbb E|V_0|=\infty\) this is true, [M, Theorem 3]). The question of Bourgain and Wang quoted in [G, Section 9.2] and the first two points of the list in [M, Section 7.1] stay open also for the potentials treated here, as far as [M, Theorem 3] does not answer them. For data of finite support with large nonlinear energy, conservation of energy keeps \(M(t)\) away from 0 (the argument of [KKFA], see [G, Section 9.2]), if \(V\) is bounded from above and \(\lambda>0\), or bounded from below and \(\lambda<0\). For the Gaussian and the Cauchy distribution this argument gives no bound for all times."

**Finding 2. Section 6.3 (line 389). Minor, credit.**

Text: "For general data a search of the literature found no result on (0.1) with linear hopping for an unbounded random potential, or for a singular Hölder continuous distribution, other than the companion notes [E], [R] and [M, Theorem 3]". This is right if "general data" means *all* data. But two results are not about special solutions and should be named here:

- The argument of [KKFA] (finding 1): all times, every dimension, all data of finite support with large nonlinear energy, every potential that is bounded on the relevant side. [KKFA] state it for uniformly distributed on-site energies and "any lattice dimension"; the proof in finding 1 covers the Cantor measure and laws that are unbounded on one side. The companion note [E, Section 9.4] names [KKFA] at the corresponding place.
- The theorem of Baldwin, which by [M, Section 7.3] gives \(\mathcal D(t)\le t^{a+o(1)}\) for \(D=1\), regular tails with \(a<1\) and data of finite support. This is a result for unbounded potentials.

*Corrected text:* "For general data I found, apart from the companion notes [E], [R] and [M, Theorem 3], which are about dimension one, only the following on (0.1) with linear hopping for an unbounded random potential or for a singular Hölder continuous distribution. For data of finite support with large nonlinear energy, conservation of energy keeps \(M(t)\) away from 0 for all times, if the potential is bounded from above and \(\lambda>0\), or bounded from below and \(\lambda<0\) (the argument of [KKFA]). For \(D=1\), regular tails \(\sim v^{-a}\) with \(a<1\) and data of finite support, \(\mathcal D(t)\le t^{a+o(1)}\) follows, as far as I can see, from a theorem of Baldwin, see [M, Section 7.3]. For the Gaussian distribution and general data I found nothing else. (For special data see also the invariant tori of Fröhlich, Spencer and Wayne quoted in [M, Section 7.3].)" The entry [KKFA] has to be added to the references.

**Finding 3. Section 6.1, last sentence of "Settled" (line 372). Minor, wording.**

Text: "So the restriction to bounded densities with compact support in [G] and [M] is not necessary." [G, Theorem B and Corollary B] (long finite times, constant 1 in front of the initial mass) are not treated in this note, so this is proved only for a part of [G].

*Corrected text:* "So the restriction to bounded densities with compact support is not necessary in [G, Theorem A and Corollary A] and in [M, Theorems 1 and 2, Corollaries 1 and 2]; [G, Theorem B and Corollary B], on long finite times, are not treated here." The opening paragraph (line 3) is acceptable, because it says "[G] (…, the maximum)".

**Finding 4. Lemma 3(a) (line 226). Trivial.** For an interval of length 0 the number \(\sup_I|P|\) can be 0. Write "a bounded interval of positive length". The degenerate case is not used.

**Finding 5. Section 5 (lines 362 to 366). Notation, optional.** \(a\) is the exponent in \(\gamma_0=n^{-a}\), but in the quoted [M, 4.2] \(a=qD(R+1)\). \(v\) is \(e^{itV}u\), but in the quoted [M, Section 5] it is the speed. One clarifying sentence is enough.

**Finding 6. Section 6.2 (optional).** Nothing is said about the literature on Proposition 3. Add: "For the literature on integer combinations of eigenvalues see [G, Section 9.3] and, for distributions without a density, [E, Section 9.3]."

## 3. Answers to the special questions

**(a) Lemma 3.** (a) and (b) are correct. \(\{v\in I:s^2-P(v)^2\ge0\}\) has at most \(\deg P\) components. The Remez type inequality [G, Lemma 1(a)] is about Lebesgue measure only; I re-derived it (nodes and Lagrange interpolation). The law enters only afterwards, through (H) on at most \(q\) intervals. So the Cantor measure is no problem. In (b) the event \(v\in I^{n_0}\) belongs to the statement.

The interval is bounded at both places where the lemma is used, although \(V\) is unbounded:

- (E3): \(I=[-\mathcal L,\mathcal L]\), \(\mathcal L\le CN^{a_0+a_1}\); \(|V_y|\le B_N\) belongs to the event.
- Section 3.4: \(I=[-L_1-1,L_1+1]\); \(V_z\in[-B_N,B_N]\) belongs to the definition of \(\mathcal E\).

In (E3) the interval can even be avoided, see 4.2 below.

**(b) Section 3.2, Lemma 5.** All probabilities are correct, with room:

- (E0): \(a_0=(A+3)/\zeta\). This is the only use of (T).
- (E1): at most \(N+1\) sets, \((N+1)\,6C_1N^2\gamma^\alpha\). (E2): \(22C_1N^3\gamma^\alpha\). Both need \(a_1=(A+5)/\alpha\).
- (E3): the exponent \(N^{3+2a_0+3a_1}\sigma^{\alpha/(4D)}\) and \(a_2=4D(A+5+2a_0+3a_1)/\alpha\) are right, and this \(a_2\) also gives \(2\sigma\mathcal L^{4D}\le\gamma/4\).
- (E4), (E5): \(a_4=(a_3+A+8)/g\). Only the box \(\Lambda\) and the punctured boxes \(\Lambda_d(z)\setminus\{z\}\) are used, so (LOC') is sufficient as stated.

*Order of the constants:* \(a_0(A,\zeta)\), \(a_1(A,\alpha)\), \(a_2(A,D,\alpha,a_0,a_1)\), \(a_3(D,A,\alpha,a_0,a_1,a_2)\), \(a_4(a_3,A,g)\), \(a_5\) (all of them), then \(C_*\). There is no circle: the number \(\mathsf b=A+5+2a_0+2a_1+a_2\), which decides the conditions on \(a_3\) and \(a_5\), contains neither \(a_3\) nor \(a_4\). Everything is uniform in \(m\le N^{1/2}\).

*Lemma 5:* I went through [G, Lemmas 2 and 5] step by step. Used are only (E0) to (E5), \(R\ge8d+6\), \(\sigma_1\le\gamma/8\), \(C(D)N^{1/2}\eta\le\sigma_1^2\gamma^4\), and \(|E_i|+|V_y|+2D-1\le D_0=2B_N+4D\), which follows from (E0). Neither the density nor the compact support is used.

**(c) Proposition 3.** All integer vectors with \(0<|k|_1\le m\) are covered at the same time, by a union over at most \(N\) sites and \((2N-1)^m\le N^{2m}\) vectors \(k'\). The case \(\sum k_i=0\) needs nothing special: \(a_0'\) is arbitrary in the proof. A single \(k_i\ne0\) is the case \(q=1\), \(P(v)=a_0'(v_1-v)+k_1'c_1\). The events \(F_{z,k'}\) contain neither the centres nor the rule by which \(z\) is chosen, so the statement holds for every choice of the centres.

The exponent: \(\log\frac1\kappa\ge C_*m^2(\log R)^2\) in general and \(C_*m^2\log R\) for compact support are what the proof gives. The two sources are the union over \(N^{2m}\) vectors against the Remez exponent \(\alpha/m\) (gives \(m^2\log N\)), and the lower bound \(c_*\ge\xi\), that is \(D_0^{6d}\) with \(d\sim m^2\log N\) and \(\log D_0\sim a_0\log N\) (gives \(m^2(\log N)^2\)).

**(d) Section 4 and [G].** Used are [G, Lemmas 6, 7, 8, 9(ii), 10, 11] and [G, 5.3, 7.2, 7.4]. I re-derived all of them for unbounded \(V\). The complete list of places where the boundedness of \(V\) or the density enters in [G, Sections 0 to 7]:

| Place in [G] | What is used | Replaced here by |
|---|---|---|
| Section 0, line 13 | global solution in \(C^1(\mathbb R;\ell^2)\), \(\sup\lvert V\rvert\le B\) | Section 0, via \(e^{itV}u\) |
| Section 1, lines 73 to 81 | "regular": \(\lvert V_x\rvert\le B\) and simple spectra; spectrum in \([-(B+2D),B+2D]\) | only simple spectra are needed; the range of the spectrum is not used in Sections 5 to 7 |
| (2.4) to (2.6), Lemma 1(b) | density | (1.3), (1.4), Lemma 3(b) |
| Section 3 | density, compact support | Proposition 1 |
| 4.1 to 4.3 (Lemmas 3, 4) | \(L_1\), \(\mathcal L\), \([-B,B]\), density | Section 3.4, Lemma 4 |
| 4.4 (Lemma 5) | \(D_0=2B+4D\) | \(D_0=2B_N+4D\), from (E0) |
| 4.5 | \(\rho_0\cdot48L_1^2\sigma_1^{-1}\omega_0^{1/m}\), \(D_0^{6d}\le N^{Cm^2}\) | \(C_1(48L_1^2/\sigma_1)^\alpha\omega_0^{\alpha/m}\), \(e^{Cm^2(\log N)^2}\) |
| Lemma 9(i), (iii) | Minami, [G, Proposition 2], (LOC) | (1.3), Proposition 3, (4.3) |
| Lemma 10, line 540 | \(\gamma_0\ge L^{-20D}\) | \(L^{-20D/\alpha}\) |
| Lemmas 8 and 11 | \(u(x,\cdot)\) differentiable, finite sums only | true for unbounded \(V\) |

In Sections 5 to 7 of [G] (lines 381 to 615) the letters \(B\) and \(\rho_0\) occur only in the lists of what constants depend on, and in the word "regular". There are no hidden places: in Lemma 8 \(V\) is absorbed in the eigenvalues \(E_i\), whose size is irrelevant. The coefficients of the normal form are divided by \(f_k\) and bounded by \(2/\kappa\); no upper bound for \(f_k\) or \(E_i\) is needed. In \(\partial_t|u(x)|^2\) the potential cancels. No energy estimate is used; conservation of energy occurs only in the remark on [KKFA].

*(4.1), (4.2):* correct, with \(m\le4pK\) and \(64/256=1/4\). *Exceptional set:* a countable union over \(p\) of Borel–Cantelli null sets and of the null set of non-simple spectra. The events contain neither \(\lambda\) nor \(u(0)\); \(\lambda,u(0)\) enter only through the non-random number \(j_1\). *Exponent:* \(\log t\ge c'j^{3/2}/\log j\) gives \(j\le C(\log t)^{2/3}(\log\log t)^{2/3}\), and for compact support \((\log j)^{-1/2}\) gives \(\frac13\). Moments of \(t^*\) and negative times are correct.

**(e) Section 5 and [M].** (5.1) quotes [M, (1.2)] exactly, and its verification with \(a=5/\alpha\) is correct: (G) fails with probability at most \(6C_1n^{-3}\), (L) with at most \(C_{\rm loc}n^4\theta^2\), (N) by Proposition 3 with \(A=2D\), and \((2K+1)r\le R/2\). Places in [M] where boundedness or the density enters:

- Proposition 1 of [M] (Minami, (LOC), [G, Proposition 2]): replaced by (5.1).
- 4.1, 4.5 and Section 5 of [M]: infinite sums over \(x\) are differentiated. For unbounded \(V\) this is justified by \(e^{itV}u\in C^1(\mathbb R;\ell^2)\), as the note says. In 4.5 the weight is cut off first.
- 4.7 of [M]: compactness of \(\{u(t'):0\le t'\le t\}\) in \(\ell^2\) uses only \(u\in C(\mathbb R;\ell^2)\).
- Lemma 1 of [M]: finite sums, \(V\) is absorbed in \(E_i\). Lemma 2 of [M]: only independence and \((6R+3)^Dp_0\le p_D\).
- 7.2 of [M] assumes \(|V_x|\le B\). It is informal and not used.

The power \((\log\frac1s)^{(2a+5)D}\) is right (\(a=4\) gives 13), \(C_0=(2a+5)D+1\), and \(\Theta(s_i)\ge2^{-3/2}\Theta(s)>\frac13\Theta(s)\). \(C_V\) does not depend on \(q,\lambda,u,d_0,t\), so all \(q\ge1\) are treated on one event. Solutions with infinite moments occur only in [M, Theorem 2], whose proof uses the bounded weight \(F\) and no moment. For \(t<0\) one uses \(\bar u(x,-t)\) on the same event.

**(f) Solutions.** Correct as stated. The right-hand side of the equation for \(v=e^{itV}u\) is jointly continuous, because \(e^{itV}\) is strongly continuous and \(\Delta\) is bounded, and it is locally Lipschitz in \(v\) uniformly in \(t\). The norm is conserved, so solutions are global. Uniqueness: a solution in the sense of the note has components that are differentiable everywhere with a continuous derivative, so \(v(t)=v(0)+\int_0^tG\) in \(\ell^2\) and \(v\in C^1(\mathbb R;\ell^2)\). Conservation of energy is used nowhere in the proofs, so it does not matter that the energy may be infinite.

**(g) Section 6 and the literature.** I checked every quoted linear result of 6.2 at the place cited ([AM] and [Min], which the note quotes second hand, only in the papers it names), and [AF], [AFS] for 6.1 and 6.3. The quotes and paraphrases are right, and so are the rows of the table in Section 0. The sentence "for large \(D\) a recent preprint claims the opposite" agrees with Liu, Shi and Zhang, hexagonmath.org/abs/2612.03331v3, Theorem 1.1. No sentence of Section 0 is stronger than what is proved.

Is a theorem on the long time behaviour of this equation, for all times, with a Gaussian or singular law known?

- *Gaussian law, general data:* I found none outside the companion notes ([E] for \(D=1\)).
- *Special data:* time-periodic solutions for the Gaussian law [AF], [AFS]; invariant tori for data that decay super-exponentially, for smooth laws such as the half-Gaussian, applicable to the discrete equation with a random potential (Fröhlich, Spencer, Wayne 1986, as described by Yuan, arXiv:1212.4559v1, Section 1).
- *Data with large nonlinear energy:* the argument of [KKFA], for laws bounded on the relevant side (finding 1).
- *Dimension one:* [E], [R], [M, Theorem 3], and Baldwin for heavy tails.

Remark (3) of [AF] also refers to "a result in one dimension". By the order of the reference list this is Devillard and Souillard, J. Stat. Phys. 43, on polynomially decaying *transmission*. It is not about wave packets.

The remark in 6.1 on moments of \(\log(2+|V_0|)\) is plausible (take \(B_N=\exp(N^\delta)\)) and is correctly marked as not written out.

## 4. Second derivations of the critical steps

I regard Proposition 3 as the critical point. The new parts of its proof are the last step (3.4) and the separation of the poles (E3). Both have a second proof that avoids the tools used in the note.

**4.1 The last step of Proposition 3, without Remez, without \(v_\pm\), without Lebesgue measure.** Fix \(z\), \(k'\) and \((V_y)_{y\ne z}\) with (i). Let \(q=|J|\), \(c_*=c_{j_0}\), \(I=[-L_1,L_1]\).

1. \(P(v)=a_0'\prod_{j\in J}(v_j-v)+\sum_{j\in J}k_j'c_j\prod_{i\in J,\,i\ne j}(v_i-v)\) has degree at most \(q\). At the pole \(v_{j_0}\) itself only one term survives: \(|P(v_{j_0})|=|k'_{j_0}|c_*\prod_{i\ne j_0}|v_i-v_{j_0}|\ge c_*\sigma^{q-1}\). So \(\sup_I|P|\ge c_*\sigma^{q-1}\), for every value of \(a_0'\).
2. On \(\mathcal E\), by (3.2), \(|P|\le s:=c_*\omega'(2L_1)^q\) with \(\omega'=\kappa/c_*+9mDc_*\gamma^{-2}\sigma_1^{-3}\).
3. If \(\mathcal E\) contained \(q+1\) points \(y_0<\dots<y_q\) with distances at least \(h\), then \(\prod_{l\ne i}|y_i-y_l|\ge h^q\,i!\,(q-i)!\), and Lagrange interpolation would give \(\sup_I|P|\le s(2|I|/h)^q/q!\), that is \(h\le h_0:=2|I|\bigl(s/(q!\,c_*\sigma^{q-1})\bigr)^{1/q}\).
4. So for \(h>h_0\) a maximal \(h\)-separated subset of \(\mathcal E\) has at most \(q\) points, and \(\mathcal E\) is covered by at most \(q\) intervals of length \(2h\). By (H), and with \(h\downarrow h_0\), \(q!\ge(q/e)^q\),

\[ \varrho(\mathcal E)\le q\,C_1(2h_0)^\alpha\le q\,C_1\Bigl(\frac{16e\,L_1^2}\sigma\Bigr)^\alpha(\sigma\omega')^{\alpha/q}. \]

This is the estimate of the note up to constants (there \(\omega=2\sigma_1\omega'\)). The union bound and the conditions on \(a_3\) and \(a_5\) are then the same. The argument works for every law with (H), and needs neither \(\sigma=2\sqrt m\,\sigma_1\) nor a count of the components of a sublevel set.

*Lower bound (c) of Lemma 5, re-derived (this is the argument of [G, Lemma 2(ii)], not a new one):* let \(j=j(i_1)\). By [G, (2.3)] \(\varphi_{i_1}(z)^2\le(E_{i_1}-\lambda_j)^2/c_j\), and by (3.2) \(|E_{i_1}-\lambda_j|\le\frac43c_j/|v_j-V_z|\le\frac43c_j/\sigma_1\). So \(c_j\ge\frac9{16}\sigma_1^2\varphi_{i_1}(z)^2\), and the path argument gives \(\varphi_{i_1}(z)^2\ge D_0^{-6d}/N\).

**4.2 The separation of the poles (E3), without the interval \(I\).** Let \(\mathcal N\) be the polynomial of the note in the \(2D\) variables \(V_y\), \(y\in Y_z\).

1. *The coefficient of \(\prod_yV_y^2\) in \(\mathcal N\) is exactly \(E-E'\).* \(\mathcal D_E\) has degree at most 1 in each \(V_y\), and coefficient 1 at \(\prod_yV_y\). The entry \((y,y')\) of the adjugate contains neither \(V_y\) nor \(V_{y'}\), so every monomial of \(\mathcal P_E\) lacks at least one variable, and \(\mathcal P_E\mathcal D_{E'}\), \(\mathcal P_{E'}\mathcal D_E\) do not contain \(\prod_yV_y^2\).
2. *Let \(Q\) be a real polynomial in \(n_0\) variables, of degree at most 2 in each, with coefficient \(a_*\ne0\) at \(\prod v_i^2\). Then \(\mathbb P(|Q|\le s)\le2n_0C_12^\alpha(s/|a_*|)^{\alpha/(2n_0)}\) for \(0<s\le|a_*|\), without any restriction to a bounded interval.* Let \(Q_i(v_1,\dots,v_i)\) be the coefficient of \(\prod_{l>i}v_l^2\), so \(Q_0=a_*\), \(Q_{n_0}=Q\), and \(Q_{i-1}\) is the coefficient of \(v_i^2\) in \(Q_i\). Let \(\vartheta=(s/|a_*|)^{1/n_0}\). If \(|Q_{i-1}|\ge|a_*|\vartheta^{i-1}\) and \(|Q_i|\le|a_*|\vartheta^i\), then \(|(v_i-\zeta)(v_i-\zeta')|\le\vartheta\) for the two zeros \(\zeta,\zeta'\) of \(Q_i\) as a function of \(v_i\), so \(v_i\) has distance at most \(\vartheta^{1/2}\) from \(\operatorname{Re}\zeta\) or \(\operatorname{Re}\zeta'\). The conditional probability is at most \(2C_1(2\vartheta^{1/2})^\alpha\). Sum over \(i\).
3. With \(n_0=2D\), \(|a_*|\ge\gamma/2\), \(s=2\sigma\mathcal L^{4D}\le\gamma/4\) (this holds, see 3(b)) the conditional probability that \(|V_y|\le B_N\) for all \(y\in Y_z\) and \(|\Phi_z(E)-\Phi_z(E')|<2\sigma\) is at most \(4D\,C_12^\alpha\bigl(4\sigma\mathcal L^{4D}/\gamma\bigr)^{\alpha/(4D)}\).

This is smaller than the bound in the note by a factor of order \(\mathcal L^{-\alpha}\), so \(a_2\) of the note is sufficient. The bound \(|V_y|\le B_N\) is needed only for \(|\mathcal D_E\mathcal D_{E'}|\le\mathcal L^{4D}\). (No change of the note is necessary.)

## 5. Numerical tests (not a proof)

Scripts and outputs are in `checks/hoelder-laws-audit-b`.

- *t1:* Lemma 3(a) for the Cantor measure and for the densities \(ax^{a-1}\), \(a=0.5,\,0.2\), \(q\le6\), 6000 polynomials each. The largest ratio left side / right side is 0.80; for the bound of 4.1 it is 0.71.
- *t2:* the one-site formulas [G, (4.3)] and (3.2) in ball arithmetic, for Cauchy, Gauss, Cantor and a law with moments of order below \(\frac14\) only. (4.3) holds to relative error \(10^{-230}\) or better, and (3.2) with ratio at most 0.22. For the last law 1400 bits are too few; those lines of `t2_out.txt` are rounding artefacts, and `t2_heavy.py` repeats them with 6000 bits.
- *t3:* the exact identities [M, (2.10)] and [G, (6.11)] in boxes of 5 or 7 points with \(|V|\) up to \(10^{7.5}\). Relative error at most \(10^{-69}\) with 80 digits; the resonant coefficients vanish.
- *t4:* all inequalities of (4.2), [G, Lemma 10], \(\mathfrak B_j\), (5.1) and [M, 4.2], in logarithmic form, for three sets of parameters. They hold from \(L=10^7\) to \(10^{12}\) on, depending on the parameters, up to \(10^{400}\).
- *t5:* the steps of Lemma 5 in boxes with \(R\ge8d+6\), Gauss, Cauchy, Cantor, 5804 modes for \(D=1\). All steps hold with room. For \(D=2\) only 8 modes satisfied the assumptions, so this says little about \(D=2\). If the quantity of (E5) is left out of \(\eta\), the quotient of \(|v_j-\Phi_z(\tilde\lambda_j)|\) and \(N^{1/2}\eta/\gamma^2\) reaches \(10^6\), where the proof allows 76 for \(D=1\). So (E5) is really needed.
- *t6:* step 1 of 4.2 in exact rational arithmetic, \(D=1,2\), 20 random cases. No failure.
- *t7:* the one-sided energy bound of finding 1(i) for the exponential law, \(\lambda<0\), \(D=1,2\), \(p=1,2\), up to \(t=20\). It holds in all four cases.

## 6. What I did not or could not check

- Propositions 1 and 2 (referee A). I re-derived Lemma 1 and Proposition 2 only briefly and found them correct.
- The proofs of [E], [R], [O] and of [M, Theorem 3]; I checked only that they are quoted correctly.
- Fröhlich, Spencer and Wayne (1986) and Fishman, Krivolapov and Soffer (2008) are not openly available. I used abstracts and descriptions by others.
- For [AF], [AFS] and W.-M. Wang, Canad. Math. Bull. (2026), I had only machine-extracted text. The scans at Project Euclid are behind a bot check, which I did not try to get around.
- The statement "nothing found" in 3(g) rests on searches of arXiv, Hexagon and the web on 30 December 2026. It is not a proof that nothing exists.
