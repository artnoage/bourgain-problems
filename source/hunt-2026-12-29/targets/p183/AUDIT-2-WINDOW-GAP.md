*Written by an independent AI agent (Grok Bot using Grok Build) about the second note, `NOTE-2-WINDOW-GAP.md` in this folder; line numbers refer to the audited file with the sha256 given below. Its findings are carried out in the paper. No human has checked the proof or this report.*

# Audit of `edges/RESULT.md` (P183, input for the core theorem)

30 December 2026. Referee report written by an AI model (Claude Opus 5.6). No human has checked this report.

**Object.** `NOTE-2-WINDOW-GAP.md`, sha256 `fd6b52a6a24fac28604879965b9dad3b53cc3f858f131a694488eaad8cd2f862` (hash checked before the first and before the third reading). Its use was compared with Section 1.3 of `NOTE-1-MAIN-PROOF.md`, sha256 `257282131a6390e6aeb51eb83ffaeac206325472d5eccbf498bc85fcde82df7e`.

**Result.** The proof is correct and complete. I read it line by line three times and re-derived every formula, constant and exponent. I found no error and no gap. The five statements (I1)–(I5) follow from it word for word. The remarks in Section 2 are editorial: none of them changes a statement, a constant or an exponent.

Notation is that of the object. "Section 6.1" etc. without further reference means a section of the object.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1 (coordinates \(g\), bounds for \(L\), bound for \(\mathbb E\|W_n\|^{-1}\)) | VALID |
| Theorem 2 (base bound, also for \(gW_jg^{-1}\), \(\nu\), \(g_*\nu\), \(f_N\)) | VALID |
| Corollary 3 (arcs of mass \(\ge b_0\)) | VALID |
| Quadratic forms (last sentence of Corollary 3) | VALID |
| Theorem 4 (matrices) | VALID |
| Theorem 5 (directions) | VALID |
| Proposition 6.1 | VALID |
| (I1) | VALID |
| (I2) | VALID |
| (I3) | VALID |
| (I4) | VALID |
| (I5) | VALID |

Variants (a), (b), (c) of Section 0 and the match with (H1)–(H4) of PLAN-3 are correct as well.

## 2. Findings

All findings are about wording. No repair of the proof is needed.

**F1. Corollary 3, last sentence (quadratic forms).** The range of \(x\) and \(j\) is not repeated. Read literally, without a range for \(j\), the sentence would be false for \(j=0\). The meaning is clear from the sentence before it and from the first line of Section 6.3. *Seriousness:* wording. *Corrected text:* "If \(p\) is a quadratic form on \(\mathbb R^2\) with \(\max_{|w|=1}|p(w)|=1\), \(x\in\mathbb P^1\), \(j\ge\lambda^{-1/3}\), and \(w_j\) is a unit vector in \(W_jx\), then …"

**F2. Section 10, definition of \(\mathcal G\) and Step 2.** The polynomials \(Q_{a,b,h}\) belong to pairs of words, not to matrices: two pairs can give the same matrix at \((E,\lambda)\) and different polynomials. *Seriousness:* notation. The proof is correct if \(\mathcal G\) is read as a family. *Corrected text:* "\(\mathcal G=(G_{\omega\omega'})_{(\omega,\omega')\in\mathcal S\times\mathcal S}\) is regarded as a family; 'for all \(a,b,h\in\mathcal G\)' means for all triples of index pairs."

**F3. Lemma 8.1, Steps 3 to 5.** Three degenerate cases are not mentioned: \(M=1\); \(r\) or \(r'\) is a nonzero constant; \(\mathcal B=0\). They are covered: for \(M=1\) the polynomial \(F\) is constant because the greatest common divisor is 1; if \(r\) or \(r'\) is a constant, then \(b_l^0=0\) and \(S_2=0\); if \(\mathcal B=0\), then \(k_1=0\). *Seriousness:* none. *Possible addition:* exactly this sentence.

**F4. Variant (a), second half.** For \(gW_mg^{-1}\) the range must also contain \(|E|\le2+\lambda\), \(\lambda\le\lambda_0\), because \(g\) is defined only there. *Seriousness:* wording. *Corrected text:* insert "for \(|E|\le2+\lambda\), \(0<\lambda\le\lambda_0\)".

**F5. Section 6.1.** \(\|\mathcal P\|\le2\) and \(\|\mathcal P-\mathcal Q\|\le2C_0\bar\varepsilon\) use \(C_0\lambda^{1/3}\le1\). This is one of the smallness conditions behind \(\lambda_0\); it is not written down. *Seriousness:* none.

**F6. For information.** At the smallest allowed scale \(|I|=\exp(-\lambda^{-1/100})\) the bound \(\lambda^{-131}|I|\) is below 1 only for \(\lambda<10^{-519}\) (values of \(\lambda\) close to 1 aside), and the window of Proposition 6.1 is empty for larger \(\lambda\). There Theorem 2 is trivially true. This is no error (the file says that \(\lambda_0\) is extremely small), but it means that every numerical experiment, in the file and here, tests the mechanism of Sections 3–6 and not the statement of Theorem 2.

## 3. (I1)–(I5), word for word

Both texts use \(W_n=A_{v_1}\cdots A_{v_n}\), the angle in \(\mathbb R/\pi\mathbb Z\), arcs of any kind (open, closed, half-open), an arbitrary stationary \(\nu\), and \(\Lambda=1/\lambda\). For the common constants take the smallest of the numbers \(\lambda_0\) and the largest of the numbers \(m_0\).

| Input | Proved by | Comparison |
|---|---|---|
| (I1) | Theorem 1, Section 2 | \(\mathbb E\|W_n\|^{-1}\le\exp(-\lambda^2\lfloor n/2\rfloor/10368)\) for all \(n\ge1\): identical; the object has it even for all real \(E\) and \(0<\lambda\le1\). \(\|\mathsf g\|\le2\lambda^{-1/3}=2\Lambda^{1/3}\): identical. \(\|\mathsf gA_\pm\mathsf g^{-1}\|=\|R(1+\varepsilon X_\pm)\|\le1+C_0\varepsilon\le1+C_0\lambda^{1/3}\). \(\lambda^2/20736\le L\le C_0\lambda^{1/3}\): identical. |
| (I2) | Theorem 2, first display | Identical: every \(x\), every integer \(j\ge\Lambda^{1/3}\), every arc with \(|I|\ge\exp(-\Lambda^{1/100})\), constant \(\Lambda^{131}\). |
| (I3) | Corollary 3 with \(b_0=\frac14\) | Identical, for \(\nu\) and for \(\mathsf g_*\nu\). \(\lambda_0(\frac14)\) is absolute. |
| (I4) | Theorem 4 | Same radius \(\exp(-m^{11/2})\), same \(c_0\), all real \(2\times2\) matrices \(B\). The third lower bound for \(m\) in Theorem 4 is \((\log(2+|E|))^{1/2}\le(\log5)^{1/2}<1.27\) for \(|E|\le2+\lambda\le3\); it is implied by \(m\ge m_0\) if \(m_0\ge2\). |
| (I5) | Proposition 6.1 | \(\mathcal P^je_n(\theta)=\mathbb E\exp(in\tau_G(\theta))\) with \(G=\tilde A_{v_j}\cdots\tilde A_{v_1}\), which has the law of \(\mathsf gW_j\mathsf g^{-1}\). Same range of \(n\) (both signs) and \(j\), all \(\theta\in\mathbb R/2\pi\mathbb Z\), bound \(|n|^{-2}\). |

*Conjugations.* The matrix \(\mathsf g\) in (I1), (I3) and (I5) is the same \(g(E,\lambda)\) of Theorem 1; (I2) is for the unconjugated \(W_j\), and the object proves it for \(gW_jg^{-1}\) too. For \(E<0\) the coordinates are \(g(E)=\mathsf Dg(-E)\mathsf D\), and this is again one fixed \(g\) for all statements.

*The three other families.* `core-b`, Section 1.2, uses the statements also for \(A_v^{-1}\), \(A_v^t\), \(A_v^{-t}\). This is justified: replace \(\mathsf g\) by \(\mathsf S\mathsf g\mathsf S\), \(\mathsf D\mathsf g\mathsf D\), \(\mathsf S\mathsf D\mathsf g\mathsf D\mathsf S\). On the circle \(\mathsf S\) and \(\mathsf D\) act by \(\theta\mapsto\frac\pi2-\theta\) and \(\theta\mapsto-\theta\), so (I5) for \(n\) becomes (I5) for \(-n\).

## 4. The proof, section by section

What follows is what I re-derived; everything agrees with the text.

**Section 1.** (1.1): \(A_-A_+^{-1}\) has the upper right entry \((E+\lambda)-(E-\lambda)=2\lambda\), and \(A_-^{-1}A_+\) the lower left entry \(2\lambda\). (1.2)–(1.6) including the signs, \(\xi_M'=\operatorname{tr}M-2\langle Me,e\rangle=-2\langle Me,e\rangle\), \(\delta_J=-\partial\). Lemma 1.1: \(\|Tf-h\|=\frac\alpha2\), hence the loss \(\alpha\) in \(\beta-\alpha\); both cases give \(\frac1{36}\). Lemma 1.2: three disjoint translates for each generator, total loss \(2(0+1+2)\alpha_i\), so \(2\ge3-6(\alpha_1+\alpha_2)\); in the non-archimedean case \(|z|\ge|2z|>1\) is needed and holds.

**Section 2.** (2.1) by multiplication. Case 1: \(\|(\begin{smallmatrix}1&c/\kappa\\0&0\end{smallmatrix})\|=1/\kappa\), so \(\|X_v\|=1\). Case 2: \(\kappa^2\le2\lambda\) and every entry of \(gA_vg^{-1}-1\) is \(O(\lambda^{1/3})\). \(1+c^2+\kappa^2\) is \(2\) in Case 1 and at most \(4\) in Case 2. The symmetry \(A_v(E)=-\mathsf DA_{-v}(-E)\mathsf D\) is right. Lower bound: \(n_1s>2\), \(n_1\le2/\lambda\), so \(D(h)\ge\frac\lambda{12}\|h\|\); \(36\cdot144=5184\); \(Q_0^n1=\mathbb E\rho_{G^{-1}}1\) with \(G=A_{v_n}\cdots A_{v_1}\); \(\rho_{G^{-1}}1=|Ge|^{-1}\ge\|G\|^{-1}\); Jensen.

**Section 3.** Lemma 3.1: the part of degree 2 is \(PQ-PQ-QP+PQ=PQ-QP\); majorant \((e^{2p}-1)(e^{2q}-1)\) with quadratic part \(4pq\). The recursion for the words is well defined, all parities are right, \(1\le c_k\le2^{k-1}\). Lengths \(1,4,10,22,28,\dots\), and \(\ell_k\le10(k-2)^2\) for \(k\ge3\) by \((i-2)^2+(j-2)^2=\frac12((k-4)^2+(i-j)^2)\). Error recursion \(\epsilon_k\le6\max(\epsilon_i,\epsilon_j)+C\sigma\); it closes with \(k^3\) because \(6/8<1\) and \(\frac68(1+\frac2{30})^3<0.911\). Proposition 3.3: the interval for \(k\) has length at least 2 and contains an odd integer; \(\sigma_*\le\sigma\le\sigma_*(1+2s^{\tau/2})\), \(k\le2s^{-\tau/4}\), \(k^3\sigma\le Cs^{1-7\tau/4}\le Cs^{1/8}\); length \(\le10\cdot2s^{-\tau}\cdot4y^2\).

**Section 4.** Lemma 4.1: \(\|\delta_Xf\|+\|\delta_Yf\|\ge\|f'\|\); \((4N+3)(4N+1)\le35N^2\); \(c_3(1-35c_3)=\frac1{140}\), \(12c_2c_3=\frac1{700}\), and \(\frac1{140}-\frac1{700}=\frac1{175}>\frac1{280}\). Lemma 4.2: Duhamel and \(|\chi(2^{-l}|n|)-\chi(2^{-l}|n+i|)|\le C2^{-l}\). Proposition 4.3: the scales \(d_l\) are in the range of Proposition 3.3; at most \(C\log N_2\) blocks; \(\sum d_l^2\le CN_1^{-2}\). The constant \(c\) does not depend on \(\tau\).

**Section 5.** Both cases of Lemma 5.1, including \(U_q\partial=\psi_q\partial U_q\), \(\partial U_q=U_q\psi_{q^{-1}}\partial\) and \(\|U_q\|\le B\).

**Section 6.** See 5(b) below. The Fejér kernel step: \(\Phi_N\ge\frac4{\pi^2}N\) on \(|t|\le\frac\pi N\), two preimages of \(I\), \(\frac1N\le2|I|\), also for \(|I|>1\). The passage from \(gI\) to \(I\) costs \(4\lambda^{-2/3}\), and \(130+\frac23<131\). The bound for \(f_N\): \(\sum(1+k)^{-2}<2\). Corollary 3: contraposition, \(\lambda\le b_0\). Quadratic forms: \(8t\ge2\sin^2\frac\ell2\), two arcs of length at most \(\pi\sqrt t\).

**Section 7.** \(\Psi\) is well defined and \(\Delta\)-equivariant. The three cases for \(z=2\lambda_*\) are exhaustive: transcendental; algebraic with \(|2z|_w>1\) at some finite place; \(2z\) a nonzero algebraic integer, so one conjugate has \(|\sigma(2z)|\ge1\) and \(|\sigma(5z)|\ge\frac52\). So \(D\ge\frac1{30}\), \(\|T^2\|^2\le1-\frac1{32400}\), and \(\lfloor m/2\rfloor\ge m/3\) for \(m\ge2\) gives \(c_0=\frac1{388800}\). In Step 3, \(\langle\Lambda(gt)1_F,1_{gF}\rangle=|tF\cap F|\), and Følner's condition is applied to finitely many \(t\).

**Section 8.** See 5(d).

**Section 9.** The exponents are \(-3m^3\), \(-8m^4\) and \(-Cm^4\log(4m3^m)=O(m^5)\), against \(m^{11/2}\). The case \(|\mathcal S|=1\) is included.

**Section 10.** Lower left entry at most \(2e^{8m^3}r\); 20 factors, \(40m\) letters, coefficients at most \(3^{40m}+1\). In Step 3 the relation (10.1) gives \(hn_0h^{-1}\in Z(n_0)\setminus\{\pm1\}\), hence \(hZ(n_0)h^{-1}=Z(n_0)\). Both normalisers are solvable. The case that all commutators are \(\pm1\) is treated.

## 5. The points of special care

**(a) Coordinates, edges, critical window, \(E=0\).** One formula for \(g\) covers \(0\le E\le2+\lambda\); the split is at \(1-c^2=\lambda^{4/3}\), and at \(E=0\) nothing special happens (\(\kappa=1\), \(\varepsilon=\lambda\)). \(u=1+2\lambda X\) and \(v=1+2\lambda Y\) do not contain \(E\), and this is also true for complex parameters. In Section 6 the energy enters only through \(\|A_+\|\le C\), \(\|g\|\le2\lambda^{-1/3}\), \(\varepsilon\le\lambda^{1/3}\) and \(\|X_\pm\|\le C_0\). So the treatment is uniform.

**(b) Section 6.1.** Order of the products: \(\mathcal P^2F(\theta)=\mathbb EF(\tau_{\tilde A_{v_2}\tilde A_{v_1}}\theta)\), so \(G=\tilde A_{v_j}\cdots\tilde A_{v_1}\). In Lemma 1.1 with \(a=\tilde A_+^{-1}\), \(b=\tilde A_-^{-1}\) one has \(ba^{-1}=gvg^{-1}\), \(a^{-1}b=gu^{-1}g^{-1}\), and \(\rho_g^{-1}\rho_{\tilde A_+}^{-1}=\rho_q\) with \(q=A_+^{-1}g^{-1}\). The inequalities between exponents, all correct:

| Needed for | Inequality |
|---|---|
| lower end of the window of Prop. 4.3 (\(\tau=\frac18\)) | \(130/4=32.5\ge32=4/\tau\) |
| upper end of the window | \(\tau/4=\frac1{32}>\frac1{100}\) |
| gain \(\gamma\) against comparison error \(\lambda^{1/3}\) | \(\frac14+\frac5{100}=\frac3{10}<\frac13\) |
| decay in \(\lambda^{-1/3}\) steps against \(6\log|n|\) | \(\frac13-\frac3{10}=\frac1{30}>\frac1{100}\) |
| (6.4), \(K=20\) | \(20(\frac14-\frac1{195})-1=3.89\ldots\ge3\) |
| (6.2) in Step 3 | \(\lambda^{-3/10}|n|^{-10}\le|n|^{-6}\) |
| sup norm | \(\frac12(-6+1)=-\frac52<-2\) |

The comparison \(\|\mathcal P^2-\mathcal Q^2\|\le6C_0\bar\varepsilon\) is right, and \(6C_0\lambda^{1/3}\le\frac\gamma2\) for small \(\lambda\).

**(c) The spectral-gap input.** No spectral-gap theorem is quoted. Proposition 4.3 is proved in the text for \(u=e^{2\lambda X}\), \(v=e^{2\lambda Y}\), with an absolute constant \(c\) and an \(s_0\) that depends only on \(\tau=\frac18\). Section 2.3 (constant \(\lambda/12\)) and Section 7 (constant \(\frac1{30}\)) use only Lemma 1.2. So uniformity in \(\lambda\) and \(E\) is visible in the proof and depends on no outside source. The papers in Section 11 are cited for ideas; I checked all these citations at the source (Section 9 below).

**(d) Theorem 4.** In Lemma 8.1 the greatest common divisor is a constant times \(\lambda^{k_0}\). \(F\) and \(G\) are coprime; the rational numbers \(r_l\) may have any height, because only degrees are used until Step 5. The resultants have degree at most \(2m^2\), their cofactors at most \(3m^2\). \(\lambda\) acts nilpotently on \(\mathcal B\), and its minimal polynomial divides \(r\), so \(k_1\le2m^2\). The two divisions do not increase the total degree, so \(\deg b_l\le8m^2\). Cramer's rule is used for a matrix of size \(O(m^4)\) with integer entries at most \(H_0\). The number \(M\) of polynomials does not enter. There are no exceptional parameters: Proposition 7.1 holds at every complex point with \(\lambda_*\ne0\).

*Search for a counterexample with short words.* I determined with Singular all coincidences \(W_\omega=W_{\omega'}\) of words of equal length \(m\le9\) over all \((E,\lambda)\in\mathbb C^2\), \(\lambda\ne0\): 99 curves and 475 isolated orbits up to symmetry, and 8426 orbits of points on the 14644 pairwise intersections of the curves. At a general point of each curve and at each of these points I counted all words (modulo random 31-bit primes, which can only increase the count). The largest number \(M(m)\) of equal words among the \(2^m\) words is

| \(m\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| \(M(m)\) | 1 | 1 | 2 | 3 | 5 | 8 | 14 | 25 | 39 |
| \(M(m)/2^m\) | .500 | .250 | .250 | .188 | .156 | .125 | .109 | .098 | .076 |

For \(m\ge5\) the maximum is attained at \(|E|=|\lambda|=\frac12\), where the letters generate \(\mathbb Z/2*\mathbb Z/3\) modulo \(\pm1\). There the exact decay rate of the \(\ell^2\) norm is \(0.01436\) per letter, about 2800 times the rate \(2c_0\) that is claimed. So there is no counterexample, and the constant \(c_0\) has a large margin.

**(e) From balls of matrices to directions.** The step does not use Theorem 4; it repeats the argument with double commutators and with cosets of a solvable group. I checked the perturbation bounds, the algebra of (10.1) and the solvability. In a search over 8000 special parameter points with all fixed directions of \(W_\omega^{-1}W_{\omega'}\) as starting points, the largest share of words with the same image was \(.5,.5,.5,.375\) for \(m=2,3,4,5\). At \(E=\lambda=\frac12\) the largest \(P(W_mx=y)\) for nine starting directions has decreased to \(.058\) at \(m=44\).

**(f) Lower bound for \(L\).** The bound \(\lambda^2/20736\) is compatible with the known behaviour, which I also computed: in the bulk \(L\approx\lambda^2/(2(4-E^2))\); at \(E=0\) the anomaly \(L/\lambda^2\to(\Gamma(\frac34)/\Gamma(\frac14))^2=0.1142\) instead of \(0.125\); at \(E=\pm2\) \(L\approx0.289\lambda^{2/3}\); at \(E=\pm(2+\lambda)\) \(L\approx\lambda^{1/2}\). So \(\lambda^2\) is the true order in the bulk and at the centre, and near the edges \(L\) is larger. The upper bound \(C_0\lambda^{1/3}\) is not sharp but true. For \(\lambda=1,\,0.7,\,0.5,\,0.3\) the minimum of \(L/\lambda^2\) over a grid in \(0\le E\le4\) is between \(0.116\) and \(0.124\).

## 6. Constants

| Constant | Place | Depends on |
|---|---|---|
| \(C_1\), \(C_2\) | Lemmas 3.1, 3.2 | nothing |
| \(c_2=\frac1{120}\), \(c_3=\frac1{70}\) | Section 4 | explicit |
| \(s_0(\tau,c_2)\), \(s_0(\tau)\) | Props. 3.3, 4.3 | \(\tau\) and the fixed \(c_2\); used only for \(\tau=\frac18\) |
| constant of Lemma 4.2, \(c\) of Prop. 4.3 | Section 4 | the fixed function \(\chi\); not on \(\tau\) |
| \(C_0\) | Theorem 1 | nothing |
| \(c'\), \(c''\), \(C\) (with \(K=20\)) | Prop. 6.1 | \(C_0\) and \(c\), so nothing |
| \(\lambda_0\) | Theorems 1, 2, Prop. 6.1, quadratic forms | nothing (list below) |
| \(\lambda_0(b_0)\) | Corollary 3 | \(b_0\) only |
| \(\frac1{10368}\), \(\frac1{20736}\) | Theorem 1 | explicit |
| \(c_0=\frac1{388800}\) | Theorems 4, 5, Prop. 7.1 | explicit |
| \(C\) in Lemma 8.1 | Section 8 | nothing; not on \(M\) |
| \(m_0\) | Theorems 4, 5 | nothing; in Variant (a) also on the metric |

Exponents: \(\frac13\) comes from \(\kappa\ge\lambda^{2/3}\); 130, 131, 132, \(\frac1{100}\), \(\frac3{10}\) from the table in 5(b); \(\frac{11}2\) is any number above 5, and 6 any number above \(\frac{11}2\). All are numbers. **So the claim that \(\lambda_0\), \(c_0\), \(m_0\), \(C_0\) and all exponents are absolute is correct.**

*Conditions that determine \(\lambda_0\)* (each holds for all small \(\lambda\) and contains only absolute constants): \(|1-c^2|\le1\) and \(1+c^2+\kappa^2\le4\); \(C_0\lambda^{1/3}\le1\); \(2\lambda<s_0(\frac18)\); \(4\lambda^{-1/100}+\log70\le(2\lambda)^{-1/32}\); \(C|n|^{-3}\ll\lambda^{1/8+1/40}\) for \(|n|\ge\lambda^{-130}\); \(12C_0\lambda^{1/30}\le c''\); \(c\lambda^{-1/30}\ge6\lambda^{-1/100}\); \(C\lambda^{1/3}\le1\) in Section 6.2; in Corollary 3 also \(\lambda\le b_0\) and \(\lambda^{-131}\exp(-\lambda^{-1/100})<b_0\).

## 7. Independent derivations

**7.1 Theorem 4 from two published theorems (complete).** This replaces Sections 7 and 8.

*Elimination.* Let \(P_1,\dots,P_M\) be as in Lemma 8.1. Choose a maximal subfamily that is linearly independent over \(\mathbb Q\); it has \(M'\le\frac12(m+1)(m+2)\) members and the same common zeros. In the three variables \(E,\lambda,t\) this subfamily and \(1-\lambda t\) have no common zero in \(\mathbb C^3\). By the arithmetic Nullstellensatz of Krick, Pardo and Sombra (arXiv:math/9911094v1, Theorem 1, \(n=3\)) there are an integer \(a\ne0\) and integer polynomials with \(a=\sum g_lP_l+g_0(1-\lambda t)\), \(\deg g_l\le12d^3\), and logarithmic height at most \(48d^3(\log H_0+\log(M'+1)+10\log4d)\), where \(d=\max(m,2)\). Put \(t=1/\lambda\). Then \(1\le\sum|P_l(E,\lambda)||g_l(E,\lambda,1/\lambda)|\), and for \(0<|\lambda|\le1\)
\[ \max_l|P_l(E,\lambda)|\ge|\lambda|^{12d^3}\max(1,|E|)^{-12d^3}\exp\big(-Cm^3\log(2mH_0)\big). \]
For \(H_0=e^{O(m)}\), \(|\lambda|\ge e^{-m}\), \(2+|E|\le e^{m^2}\) this is at least \(\exp(-C'm^5)\), as in Section 9; for \(|E|\le3\) it is even \(\exp(-C'm^4)\).

*Coincidences.* For \(\lambda_*\ne0\) the matrices \(u_*,v_*\) are unipotent with different fixed points, so the group that they generate is Zariski dense in \(SL_2\) and not amenable. Breuillard's uniform gap (arXiv:0804.1395v1, Corollary 1.6) with \(d=2\), the set \(\{1,u_*,v_*\}\) and the group \(\Gamma\) gives \(\|f-\Lambda(u_*)f\|+\|f-\Lambda(v_*)f\|\ge c\|f\|\) with an absolute (not explicit) \(c>0\), instead of (7.1). Lemma 1.1 then gives \(\|T^m\|\le e^{-2c_0m}\). With these two replacements Sections 9 and 10 give Theorems 4 and 5 with absolute constants.

**7.2 Exact coincidences without the regular representation (complete, same \(c_0\)).** Extend \(\iota\) from Section 7 to an embedding of \(\mathbb Q(\lambda_*,E_*)\) into \(\mathbb C\) or into a finite extension \(\mathbb K'\) of a completion \(\mathbb Q(z)_w\) (for transcendental \(z\) send \(z\) to a transcendental number of absolute value larger than 2). Let \(\rho\) be the natural unitary representation of \(\Gamma\) on \(L^2(\mathbb P^1(\mathbb K'))\) (as in (1.2), with the square root of the density of the image measure). Lemmas 1.1 and 1.2 give \(\|T_\rho^m\|\le e^{-2c_0m}\). The number \(\langle\rho(h)1,1\rangle\) is positive for all \(h\in\Gamma\), and it is 1 for \(h=1\). If \(W'\) is an independent copy of \(W=W_m^*\), then
\[ \max_gP(W=g)^2\le P(W'=W)\le\mathbb E\langle\rho(W'^{-1}W)1,1\rangle=\|T_\rho^m1\|^2\le e^{-4c_0m}. \]

**7.3 Theorem 5 without amenability (complete, constant changed only through \(m_0\)).** By (10.1) \(\Theta\) preserves a set of one or two points of \(\mathbb P^1(\mathbb C)\): the fixed points of \(n_0\), or, if all commutators are \(\pm1\), the fixed points of any element of \(\Theta\) other than \(\pm1\). (If there is no such element, every point is fixed.) So \(P(\mathcal S)\le2\max_{\xi,\eta}P(W_m^*\xi=\eta)=2\max\langle T^m1_\xi,1_\eta\rangle\) on \(\ell^2(\Gamma\xi)\). If one extends \(\iota\) also to the coordinate of \(\xi\), the orbit \(\Gamma\xi\) embeds equivariantly into some \(\mathbb P^1(\mathbb K')\) as in 7.2, so Lemma 1.2 applies on \(\ell^2(\Gamma\xi)\) with the same constant. Hence \(P(\mathcal S)\le2e^{-2c_0m}\le e^{-c_0m}\) for \(m\ge(\log2)/c_0\).

**7.4 Proposition 6.1 by a second route (independent for the gain, the gap and the iteration; the last two steps are the same).**

*Gain.* For \(\mathcal Q=\frac12(\rho(a)+\rho(b))\) one has exactly \(\|f\|^2-\|\mathcal Q^2f\|^2=\frac12\mathbb E\|f-\rho(\gamma)f\|^2\), where \(\gamma=g_2^{-1}g_1^{-1}g_1'g_2'\) with independent uniform \(g_i,g_i'\in\{a,b\}\). Of the 16 equally likely choices of \((g_1,g_2,g_1',g_2')\), 4 give \(\gamma=(a^{-1}b)^{\pm1}\) and 2 others give \(\gamma=a^{-1}(a^{-1}b)^{\pm1}a\). With \(\alpha,\beta\) from the proof of Lemma 1.1 the gain is therefore at least \(\frac18\alpha^2+\frac1{16}\beta^2\ge\frac1{24}(\alpha+\beta)^2\), which implies Lemma 1.1.

*Gap.* Instead of Proposition 4.3 one can use the gap of [P311] (Proposition in its Section 4: \(D(f)\ge2\lambda^\tau(\log N)^{-5}\|f\|\) for spectrum in \(\lambda^{-m}\le|n|\le N\), \(m=\lceil8/\tau\rceil+3\)), which is proved with words from the Solovay–Kitaev iteration and with wave packets. With \(\tau=\frac1{10}\), \(m=83\), it gives \(\gamma\ge c\lambda^{1/5+1/10}\), the same exponent \(\frac3{10}\). I read that proof once and found no error, but I did not audit it.

*Iteration.* Let \(a_l(j)=\|\chi_l\mathcal P^je_n\|\), with one more block for \(|k|\le3\). The letters are \(R(1+O(\bar\varepsilon))\), and \(R\) commutes with \(\chi_l\). By (6.1) and Lemma 4.2, \(\|\chi_l\mathcal P^2-\mathcal Q^2\chi_l\|\le C\bar\varepsilon\). By integration by parts \(\|\chi_l\mathcal P^2\chi_{l'}\|\le C_K\bar\varepsilon2^{-K\max(l,l')}\) for \(|l-l'|\ge4\). With the weights \(2^{K_1|l-l_n|}\), \(2^{l_n}=|n|\), \(K_1\) a large fixed number and \(K\) larger, these two bounds give \(a_l(j)\le C2^{-K_1|l-l_n|}\) for even \(j\le\lambda^{-1/3}\). In the window \(|l-l_n|\le\frac14l_n\) the gap gives \(\sup_la_l(j+2)\le(1-\gamma+C\bar\varepsilon)\sup_la_l(j)+C|n|^{-K_1/4}\), hence \(\|\mathcal P^{j_2}e_n\|\le|n|^{-6}\) as in Step 3. (Lemma 5.1 is then needed only for \(\rho_q\).) The sup-norm step and the Fejér kernel are as in the text.

I have no derivation of Theorem 2 that avoids a restricted spectral gap.

## 8. Tests (not part of any proof)

- *The five scripts of the author* run and agree with what the file says about them; in `check_density.py` the largest density is 7.71, and the file says at most 8.
- *Exact algebra* (`a1_exact.py`): (1.1), (1.3), (2.1), both cases, all symmetries, the conjugations in Section 6, the law of \(\gamma\) in 7.4, all rational constants, \(\ell_k\le10(k-2)^2\) for \(k\le20000\), \(1\le c_k\le2^{k-1}\) for \(k\le3000\).
- *Proposition 3.3 as stated* (`a2_words.py`, high precision, \(k\) and \(n\) chosen as in the proof): for \(\tau=\frac12,\frac14,\frac18\) and \(s\) down to \(10^{-200}\) the relative error is at most \(10^{-5}\) (needed: \(\frac1{120}\)), and \(\|\mathcal E_k\|\le0.51\,k\sigma\).
- *Gap* (`a3_gap.py`): smallest value of \((\|f-\rho_uf\|^2+\|f-\rho_vf\|^2)^{1/2}\) for unit \(f\) with spectrum in \([N,2N]\). For \(s=0.02\) it is \(0.98\) and \(1.29\) at \(N=64,128\), drops to \(0.14\) at \(N=256\) and grows again to \(0.27\) at \(N=2048\); for \(s\ge0.05\) it is at least \(0.36\) for all \(16\le N\le2048\). So the gap is much larger than \(s\) for \(N>1/s\), as the mechanism predicts.
- *Lyapunov exponent* (`a4_lyap.py`, `a10_lyap_large.py`): see 5(f). In all cases \(\|X_\pm\|\le1.52\) and \(\|g\|\lambda^{1/3}\le1.44\).
- *Coincidences* (`a5_coinc.py`, `a6_atoms.py`, `a7_dirs.py`, `a8_modular.py`, `a11_dirsearch.py`): see 5(d), (e).
- *Lemmas* (`a9_lemmas.py`, `a9b.py`): Lemma 5.1 in 400 random cases (largest quotient of the two sides 0.023); Lemma 1.1 (smallest gain \(0.057D^2\)); Lemma 4.2 (the constant saturates for large \(l\)); the arcs in Corollary 3; Lemma 8.1, Step 3, for random ideals with \(m\le6\) (\(k_1\le6\)).

## 9. Sources checked

Each at the version and place that the file cites:

- J. Bourgain, arXiv:1307.6867v1 (25 July 2013), Section 0: (0.10)–(0.11), (0.13) with the attribution to Shubin, Vakilian and Wolff, (0.15)–(0.17), \(|E|<2-\delta\), and the quoted sentence about the edges. Correct.
- E. Breuillard, A. Gamburd, arXiv:0911.3022v1 (16 November 2009), Sections 2.1 and 2.2. Correct.
- J. Bourgain, arXiv:1101.2148v1 (11 January 2011), Section 0, and E. Hart, B. Virág, arXiv:1506.06385v1 (21 June 2015), Theorem 1: neighbourhoods of \(0\) and \(\pm2\) are excluded. Correct.
- [P311]: Theorems 1 and 3 and the remark after Theorem 3 say what the file reports. Correct.
- Hokanson's `body.tex`, section "Product entropy at polynomial depth". Correct.

None of these is used as a theorem in the proofs. For 7.1 I also read T. Krick, L. M. Pardo, M. Sombra, arXiv:math/9911094v1, Theorem 1, and E. Breuillard, arXiv:0804.1395v1 (9 April 2008), Corollary 1.6.

## 10. What this audit does not cover

- The core proof (`core-b`), except the comparison in Section 3 above.
- The author's statements about novelty.
- The proofs in the cited papers, including the two theorems used in 7.1. The proof in the object does not need them.
- Author and referee are both AI models. There is no formal verification.
