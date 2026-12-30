*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-KLEIN-GORDON.md` (Sections 1 to 3, and the statements about the linear operator in Sections 0 and 8). The findings are corrected in the published version. sha256 of the original report: bc13f5bfb2c4ba6114e25529f525c5c1395d8c5119cba7baacd380c21f019482.*

# Audit A of `RESULT-KLEIN-GORDON.md`

*30 December 2026. Object: `RESULT-KLEIN-GORDON.md` in its first version, 74084 bytes, sha256 `ea7c35d1af544c450ccb321cc9f1cbc9335b3149b176b88c8e8de8ca7ba5f8cd`. My part: Sections 1, 2, 3 and the statements about the linear operator in Sections 0 and 8. I did not open any report of another reader.*

[G], [H], [E], [M] are the companion notes. \(C_1:=(\frac{9D}2+\frac89)c_0^{-1/2}\) is notation of this report only.

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.** I found no mathematical error and no gap. Every lemma and Proposition 1 are correct as they stand. The fixes are a few words in two remarks that are used nowhere else in the text (findings 1 and 2); both remarks are correct in substance. Findings 3 to 5 are optional clarifications.

| Item | Verdict |
|---|---|
| Section 0, linear statements (\(c_0\le H\le B_1\), Example (1), simple spectrum, centres, point (1) of "What is new") | VALID |
| Proposition 1 | VALID |
| 1.1 Normalisation | VALID |
| 1.2 Vector field, energy, constants \(s_1,c_2,\eta_0\) | VALID |
| Lemma 1 | VALID |
| Global solutions in cases (A) and (B), (1.2) | VALID |
| 1.3 Energy current (1.3) | VALID |
| (2.1); (2.2) and (2.3) as quotations | VALID |
| Lemma 2 | VALID |
| End of the proof in case (I) | VALID |
| Remark (bounded densities) | VALID WITH MINOR FIXES (finding 1) |
| 2.2, case (II): (2.4), (2.5), Claims 1 and 2, end of the proof | VALID |
| Remark on \(\mathsf h(E_i)\) | VALID WITH MINOR FIXES (finding 2) |
| (3.1), definition of good points, Lemma 3 | VALID |
| Section 8, linear statements and the attributions [DHP, Theorem 5], [BG, Lemma 5.1] | VALID |

General questions. No constant is used before it is chosen, and none depends on something it must not depend on: the order \(a_1,a_2,a_3,a_4,a_5,C_*\) in case (I) and \(\mathsf a_1,(c_{10},C_{11}),\mathsf a_2,\mathsf a_3,\mathsf a_4,J,C_*\) in case (II) has no circle, and only \(\mathsf a_2,\mathsf a_3\) and the number \(J\) of cuts depend on \(m\), as is said. I found no unstated genericity or smallness assumption. The companion notes are quoted exactly, and their hypotheses are satisfied where they are used.

## 2. Findings, with corrected text

None of them affects a theorem. With the corrected texts the two remarks in findings 1 and 2 are complete.

1. **Remark (bounded densities), 2.1. Trivial.** If (LOC') is replaced by (LOC) of [G], the number \(g\) in (3.1) must be the rate in (LOC), not the one in (LOC'). With this \(g\) the remark is correct with the same \(r\): \(\mathbb E\,Q(x,y)\le C_{\rm loc}e^{-g(r-1)}\le C_{\rm loc}\theta^2\) for \(|x-y|\ge r-1\), so (G0) fails with probability at most \(C_{\rm loc}n^{5/2}\theta\). *Add at the end:* "(\(g\) in (3.1) is then the rate in (LOC), and we may take \(g\le1\))".

2. **Remark at the end of 2.2 (numbers \(\mathsf h(E_i)\)). Trivial.** The remark is correct, but in case (I) the proof needs one more sentence. \(\mathsf h\) is given only on \([c_0,B_1]\), and Lemma 2 inserts \(\lambda_j+e_j(v)\) for all \(v\in\mathcal D_J\subset[-B,B]\). For \(v<2D+c_0\) this is an eigenvalue for a potential that is not in \([2D+c_0,B]\), so its position needs an argument. (For the root there is no such question, since (2.1) holds on \([\frac{c_0}2,\infty)\).) *Corrected text:* "The same proofs work for the numbers \(\mathsf h(E_i)\) in place of \(\sqrt{E_i}\), if \(\mathsf h\) is real and twice continuously differentiable and \(\mathsf h'\ne0\) on \([c_0,B_1]\); the constants then depend on \(\mathsf h\), too. (In Lemma 2 take only \(v\in\mathcal D_J\cap[2D+c_0,B]\). This does not change the \(\varrho\)-measure, and then \(\lambda_j+e_j(v)\) is an eigenvalue of \(H_\Lambda\) with \(V_z=v\) and lies in \([c_0,B_1]\). Put \(\hat c_j=\mathsf h'(\lambda_j)c_j\); if \(\mathsf h'<0\), replace \(\mathsf h\) by \(-\mathsf h\).)" (With the parameters of 2.1 the restriction is not even necessary: \(\lambda_j\) has at least the distance \(2D(1-\cos\frac\pi{2R+2})\ge N^{-2}\) from the ends of \([c_0,B_1]\), and \(|e_j(v)|\le\frac{\sigma_1\gamma^2}{30D}<N^{-2}\).)

3. **Lemma 2, quantifiers. Wording, optional.** "There is \(C\) such that for every \(\kappa>0\)" comes after \(z,V,J,k\) have been fixed. By the conventions in 1.1 and at the beginning of Section 2 the constant is uniform, and the proof gives this. *Clearer:* "Let \(\gamma,\sigma_1\in(0,1]\) … There is \(C<\infty\), which depends only on \(D,c_0,B\), such that for all \(z,(V_y)_{y\ne z},J,(k_j)\) as above and every \(\kappa>0\) …".

4. **1.1. Wording, optional.** After "\(\operatorname{supp}\varrho\subset[2D+c_0,B]\)" *add* "(\(c_0,B,C_\varrho\) now stand for \(c_0/|\varepsilon|\), \(B/|\varepsilon|\), \(|\varepsilon|^\alpha C_\varrho\))".

5. **8.2. Precision, optional.** [DHP, Theorem 5] also assumes that \(m\) is even, that \(|\sigma_k|\le m\), and that the density is continuously differentiable with compact support in \((0,\infty)\); without this \(C_m\) would depend on the \(\sigma_k\), too. "The same determinant occurs" is right up to the factor \(\prod_l\omega_l^{-2}\): [DHP] use the derivatives of orders \(1,\dots,m\), [BG] those of orders \(0,\dots,K-1\).

## 3. Answers to the questions (a) to (g)

**(a) Lemma 1, solutions, (1.3).**

- \(|\chi_x-\chi_y|\le\eta_0\chi_y\) is correct. The quadratic part is at least \(\frac12\sum W_xp_x^2+(\frac{c_0}2-D\eta_0)\sum W_xq_x^2\). For \(x\notin\mathsf B\) with \(G_x(q)<0\) all \(|q_{x+y}|\le s_1\le1\), so \(|G_x|\le\mathsf g s_1\sum_{y\in\mathsf N}q_{x+y}^2\), and these terms cost at most \(\frac{c_0}4(1+\eta_0)\sum W_xq_x^2\). The bracket is exactly \(\frac{c_0}4-\eta_0(D+\frac{c_0}4)=\frac{c_0}8\ge\frac{c_2}2\). The hypothesis on \(W\) is needed for both orders of \(x,y\), and it is assumed for both.
- All monomials of \(G\) have degree at least 3, and \(\ell^2\subset\ell^3\cap\ell^\infty\). So \(\mathcal H\) is finite and \(C^1\) on \(\ell^2\times\ell^2\), the vector field is locally Lipschitz, and \(\mathcal H\) is conserved along every solution with \(\ell^2\) data, as long as it exists.
- Case (A): \(\nu\le2\mathcal H/c_2\), hence global existence. Case (B): \(s_G\le s_1/2^{3/2}\), and (1.2) with the continuity argument is correct. \(s_G\) depends only on what is claimed.
- (1.3): differentiation, exchange of names, cancellation of \(y=x\) and absolute convergence are correct.

**(b) Section 2.1 against [H, Section 3].**

- (2.2) is [G, (4.4)], and (2.3) is [H, Lemma 5] = [G, Lemma 5]. Since \(\sigma_1\gamma^2\le c_0\), \(|e_j|\le\frac{\sigma_1\gamma^2}{30D}<\frac{c_0}2\). The error of the expansion is at most \(C_1c_j^2/(\gamma^2\sigma_1^3)\), the same order as in [H]; the quadratic term of the root, of order \(c_j^2/\sigma_1^2\), is absorbed because \(\sigma_1\gamma^2\le c_0\). Against the main term \(\hat c_*/\sigma_1\) the relative error is of order \(mc_*/(\gamma^2\sigma_1^2)\), and this is the second term of \(\omega\).
- Lower bound: \(|\mathsf r(v_-)-\mathsf r(v_+)|\ge\frac{4\hat c_*}{3\sigma_1}\), so \(|a_0'+\mathsf r|\ge\frac{2\hat c_*}{3\sigma_1}\) at one of \(v_\pm\). Both points have distance at least \(\sigma_1\) from all \(v_j\), \(j\in J\). They may lie outside of \([-B,B]\); this is harmless, since only the explicit rational function is evaluated there.
- Law without density: [H, Lemma 3(a)] is applied correctly (at most \(q\) intervals, Remez for the length, then (I) for each interval).
- There are at most \(N(2N-1)^m\le N^{1+2m}\) pairs \((z,k')\). The factor \(m(L_1^2/\sigma_1)^\alpha\) costs \(N^{2+2a_1+a_2}\). With \(\omega_0\le N^{-(2+\mathsf b)m^2/\alpha}\) the sum is at most \(CN^{-A-2}\). The first term of \(\omega_0\) is \(CN\kappa D_0^{6d}/\sigma_1\) with \(D_0^{6d}\le CN^{6a_4m^2\log D_0}\), so \(a_5\) controls it; the second one is at most \(Cm^2N^{4a_1+2a_2-2a_3m^2}\), so \(a_3\) controls it.
- Nothing about \(\sum_ik_i\) is used, so vectors with \(\sum_ik_i\ne0\) and vectors with a single entry are included.

**(c) Section 2.2 against [E, 5.4 to 5.6].**

- (2.4) follows from [E, Lemma 5(a), (b)]; its hypotheses hold by (T1), (i), (ii). (2.5) holds with \(C=c_0^{-1/2}\).
- \(\mathcal S,\hat\beta_\lambda,\mathfrak g_\lambda\) and \(\sum\mathbf k^{(j)}(\lambda)\sqrt\lambda\) are \(\mathfrak F_j\)-measurable, and \(\hat X_j\) is \(\mathfrak F_{j+1}\)-measurable, so \(\mathcal B_j\in\mathfrak F_{j+1}\).
- Claim 1: [E, Lemma 8] is stated for arbitrary real \(\mathcal L,\beta_i\) with \(\max|\beta_i|>0\), and in its proof \(\mathcal L\) cancels in the differences \(X^{S'}-X^S\). The energies in it are still the eigenvalues \(\lambda\), not their roots, as it must be. I checked the proof of [E, Lemma 8] line by line, with Lemmas 6 and 7, on which it rests.
- Claim 2: \(|\hat F_{j+1}-\hat X_j|\le m\bigl(\frac4{\gamma^3c_0^{1/2}}+\frac2{\gamma^2c_0^{3/2}}\bigr)\mathsf w_j^2\). The three error terms are at most \(CN^{-\mathsf a_2-1}\mathsf w_j\) by (5.18) with (iv), by (5.17) with (i), and by \(\mathsf a_3=\mathsf a_2+\mathsf a_1+2\). Since \(\max|\hat\beta_\lambda|\ge\mathsf w_j/(2B_1^{1/2})\), one power of \(N\) is left and absorbs all constants.
- Atoms: \(\hat X_j=\infty\) does not belong to \(\mathcal B_j\); no density and no continuity of \(\varrho\) is used.

**(d) Lemma 3.**

- \(L\le r\le\frac2g(K+2)L+2\) and \(R=8(K+1)r\le C(K+2)^2L\). This is at most \(CL^2/\log L\) in case (I) and \(CL^{15/13}\) in case (II). So \(L\le R\le L^2\) for small \(s\).
- (G0), case (I): \(e^{-g(r-1)}\le\theta^2\) and \(|\varphi_i(x_i)|\ge n^{-1/2}\) give \(|\varphi_i(x)|\le n^{1/2}\theta^2\le\theta\); the exceptional probability is at most \(Cn^4\theta^2\). Case (II): [E, Proposition A(b)] applies, because \(n\le17(K+1)r\) and so \(C\sqrt n\le r-1\).
- (G1): \(6C_\varrho n^2\gamma_0^\alpha=6C_\varrho n^{-2}\) for \(a=4/\alpha\); in case (II) [E, Proposition B] with \(A=2\).
- (G2): \(C_*m^2\log R\le2C_*P^2c_1^2L\le\frac L8\), so \(\kappa=e^{-L/8}\le R^{-C_*m^2}\) and \(R\ge L\ge C_*m^2\log R\). In case (II) \(C_*m^{13}\le L\le R\) and \(C_*m^{12}(\log R)^2\le CL^{12/13}(\log L)^2\le\frac L8\).

**(e) Is (LOC') available?** Yes. I checked the proof in [H, Section 2] line by line, including [E, Lemma 1(a)], on which the case \(D=1\) rests. Under (I) and (0.1), (LOC') holds for \(D=1\) with every \(\varepsilon\ne0\), and for \(D\ge2\) with \(|\varepsilon|^\alpha C_\varrho<\frac1{32D^2}\). No moment is needed, and (T) is trivial for compact support. The smallness for \(D\ge2\) is used only for (LOC'), so the sentence "everything holds whenever the hypothesis (LOC') of [H] is true" in 8.1 is correct.

*Without [H]* the following remains:

- bounded densities, by [G] (\(D=1\): every \(\varepsilon\); \(D\ge2\): \(|\varepsilon|\,\|\rho\|_\infty<\frac1{64D^2}\)), with the rates of case (I);
- for \(D=1\) every other law, through case (II) and [E], with the weaker exponents \(\frac{13}{14}\), \(\frac{14}{13}\);
- for \(D\ge2\) nothing else.

**(f) Numerical tests.** See Section 5. Nothing contradicts any statement.

**(g) Attributions.** Correct. I opened the sources.

- [DHP] (arXiv:2308.11243v2), Theorem 5, p. 19: the bound \(C_m|I|^m\epsilon^{1/(2m(m+1))}\) is as quoted. The proof shifts all \(\omega_x^2\) by the same number and uses a Vandermonde determinant. "Constants are allowed to depend on \(m\), but we will not indicate this dependence explicitly." The two quotations are on p. 4 ("relies crucially on the fact") and p. 3 ("would expect a spreading slower than any polynomial in time").
- [BG] (arXiv:math-ph/0411011v1), Lemma 5.1, p. 33: the determinant of the derivatives of the frequencies with respect to the mass, reduced to a Vandermonde determinant.
- In addition: Liu and Wang (arXiv:2201.00173v1), Theorem 2.1 with its proof, varies \(V_l\) at one site near the centre of one eigenfunction; Huveneers (arXiv:1203.3587v5), Section 5.1, contains the heuristic remark on the denominators. Both are quoted correctly.

## 4. Second derivation of the most critical step (Lemma 2)

This is the only place in case (I) where \(E_i\) is replaced by \(\sqrt{E_i}\) in an estimate of probability. The following proof does not use the points \(v_\pm\) and does not count intervals. (Step 3 is the interpolation of [G, Lemma 1(a)], done directly with \(\varrho\).)

**Statement.** *Let \(0<\gamma,\sigma\le1\), \(\sigma_1=\sigma/(2\sqrt m)\), \(\sigma_1\gamma^2\le c_0\), let \(z,(V_y)_{y\ne z},J,(k_j)\) be as in Lemma 2, and \(q=|J|\). Then for every \(\kappa>0\)*

\[ \varrho\bigl(\{v\in\mathcal D_J:|\hat F(v)|\le\kappa\}\bigr)\le C_\varrho\,q^{1-\alpha}\Bigl(\frac{22L_1^2}{\sigma_1}\Bigr)^\alpha(\omega')^{\alpha/q},\qquad\omega'=2B_1^{1/2}\Bigl(\frac{\sigma_1\kappa}{c_*}+\frac{C_1m\,c_*}{\gamma^2\sigma_1^2}\Bigr). \]

*With \(C=2B_1^{1/2}\max\{1,C_1\}\) in the definition of \(\omega\) we have \(\omega'\le\omega\), so this implies Lemma 2.*

*Step 1 (exact expansion).* For \(\lambda\ge c_0\), \(\lambda+e\ge0\)

\[ \sqrt{\lambda+e}-\sqrt\lambda=\frac e{2\sqrt\lambda}-\frac{e^2}{2\sqrt\lambda\,(\sqrt{\lambda+e}+\sqrt\lambda)^2} , \]

and the last term is at most \(e^2/(2c_0^{3/2})\). With (2.2), \(|e_j|\le\frac{4c_j}{3\sigma_1}\) and \(\frac1{c_0\sigma_1^2}\le\frac1{\gamma^2\sigma_1^3}\) we get \(|\hat F-a_0'-\mathsf r|\le C_1mc_*^2/(\gamma^2\sigma_1^3)\) on \(\mathcal D_J\).

*Step 2 (lower bound at a complex point).* Let \(\hat c_{j_0}=\hat c_*\) and \(\rho_0=\frac\sigma2=\sqrt m\,\sigma_1\). In the disc \(|w-v_{j_0}|\le\rho_0\) the function \(a_0'+\mathsf r(w)\) has no other pole, because \(|v_j-v_{j_0}|\ge\sigma\). Its residue at \(v_{j_0}\) is \(-k_{j_0}\hat c_*\). By the residue theorem \(\hat c_*\le\rho_0\max_{|w-v_{j_0}|=\rho_0}|a_0'+\mathsf r(w)|\). Let the maximum be attained at \(w_0\). Then \(|v_j-w_0|\ge\rho_0\) for all \(j\in J\), and so \(|\hat P(w_0)|\ge\hat c_*\rho_0^{q-1}\).

*Step 3 (Remez for a Hölder law).* Let \(P\) be a polynomial of degree at most \(q\), \(|P|\le s\) on a Borel set \(\mathcal E\) with \(\beta=\varrho(\mathcal E)>0\), and \(|w_0-y|\le\mathsf D\) for \(y\in\mathcal E\). As \(\varrho\) has no atoms, there are \(y_0<\dots<y_q\) in the closure of \(\mathcal E\) with \(\varrho(\mathcal E\cap(-\infty,y_i])=\frac{i\beta}q\). By (I) \(y_i-y_l\ge(i-l)h\) for \(i>l\), \(h=(\frac\beta{qC_\varrho})^{1/\alpha}\). Lagrange interpolation at these points gives

\[ |P(w_0)|\le s\Bigl(\frac{\mathsf D}h\Bigr)^q\sum_{i=0}^q\frac1{i!\,(q-i)!}=s\Bigl(\frac{\mathsf D}h\Bigr)^q\frac{2^q}{q!}\le s\Bigl(\frac{2e\mathsf D}{qh}\Bigr)^q,\qquad\text{so}\qquad\beta\le C_\varrho q^{1-\alpha}(2e\mathsf D)^\alpha\Bigl(\frac s{|P(w_0)|}\Bigr)^{\alpha/q}. \]

*Step 4.* Take \(P=\hat P\), \(s=(\kappa+C_1mc_*^2/(\gamma^2\sigma_1^3))(2L_1)^q\) and \(\mathsf D=2L_1\ge L_1+B+\frac12\). By Step 2 and \(\hat c_*\ge c_*/(2B_1^{1/2})\), \(s/|\hat P(w_0)|\le\sqrt m\,\omega'(2L_1/\rho_0)^q\). Insert this in Step 3 and use \(8e\le22\) and \((\sqrt m)^{\alpha/q-\alpha}\le1\). \(\square\)

The exponent \(\alpha/|J|\) cannot be improved in general: in test F the measure is of order \((\kappa/c_*)^{1/2}\) for \(|J|=2\), \(\alpha=1\) (numerical observation).

## 5. Numerical tests (evidence, not proof)

Scripts and outputs are in `checks/klein-gordon-audit-a`.

| Test | What | Result |
|---|---|---|
| A | (1.3), (4.1) and conservation of \(\sum e_x\), \(D=1,2,3\), random \(G\) of degree at most 6, exact rational arithmetic | all identities exact |
| A, A2 | Lemma 1 with extremal weights, \(c_0\) from 0.01 to 40; negative \(G\) with \(\lvert q\rvert\le s_1\) | never below the claimed bounds; closest ratio 1.02 (\(D=1\), \(c_0=40\)) |
| B | (2.2), expansion of the root with the constant \(C_1\), lower bound at \(v_\pm\); 60 digits, \(D=1\) (\(H'\) on 28 sites), \(D=2\) (48 sites), uniform and Cantor law | 57 cases, no violation |
| C2 | (2.4), (2.5), \(\lvert\hat F_{j+1}-\hat X_j\rvert\) with explicit constants; two-valued \(V\), 301 sites, 420 digits | 145 typical cases, no violation |
| D | \(\min\lvert\sum k_i\omega_i\rvert\) separately for \((\lvert k^+\rvert_1,\lvert k^-\rvert_1)=(1,1),(2,1),(2,2),(3,1),(3,2),(3,3)\), so for \(\sum k_i=0,1,2\); uniform, Cantor, two-valued; \(D=1\) (\(R\le80\)), \(D=2\) (\(R\le4\)); \(n\) modes in the half box | smallest value \(4\cdot10^{-12}\); for \(\sum k_i=0,1\) the medians scale roughly like \(n^{-\lvert k\rvert_1}\) |
| E | designed resonance: two values \(a=(5\sqrt5-4)/3\) and \(a+1\), for which \(2\omega_2=\omega_1\) in the infinite medium (\(\sum k_i=1\)) | \(\lvert2\omega_2-\omega_1\rvert\) decays like \(e^{-0.96\ell}\) in the length \(\ell\) of the homogeneous surroundings; in random boxes the median is about \(2N^{-2}\), as without the resonance |
| F | Step 3 of Section 4 (12000 random polynomials); Lemma 2 when \(\hat F\) has a double zero | bounds hold; measure of order \((\kappa/c_*)^{1/2}\) |
| G | exact minimum over **all** \(0<\lvert k\rvert_1\le m\), \(m=4,6,8,10\), 33 sites, modes in the half box (at most 19); uniform, Cantor and two two-valued laws | medians within a factor 2.2 of those for independent uniform frequencies; for \(m=10\) the minimiser has \(\sum k_i\ne0\) in 25% to 63% of the boxes |
| H, H2 | finding 2: position of \(\lambda_j+e_j(v)\) for the lowest eigenvalue \(\lambda_j\) of \(H'\), \(D=1\), \(v=v_j+\sigma_1<2+c_0\), if only the hypotheses of Lemma 2 are assumed; exact root | 6848 random examples, always in \([c_0,B_1]\); largest \(\lvert e_j(v)\rvert/(\lambda_j-c_0)=0.02\) |

Tests E and G are my attempts to break Proposition 1. Both failed. Test G also shows that the combinations with \(\sum k_i\ne0\) are not a formality.

## 6. What was read, and limits

- Refereed line by line: the object in my part; [H, Sections 1 to 3]; [E, Sections 1 to 5], including Lemmas 6, 7 and 8; [G, Sections 2, 3, 4.1 to 4.5 and Lemma 9(iii)]. I found no error in them, either.
- Read, but not refereed: [M].
- Sections 4 to 7 were read only as far as necessary to understand how Sections 1 to 3 are used. They belong to the other auditor.
- I did not check the claim of novelty in 8.3, nor the attributions in 8.2 that do not concern the linear operator.
