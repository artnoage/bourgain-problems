*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-SMALL-LOSS-WHOLE-RANGE.md` (Sections 7 to 12 and the Appendix). Findings 1 to 6 (F1 to F6) are carried out in the published version; for finding 7 the letters are kept, and a paragraph at the end of Section 1 lists their meanings. sha256 of the original report: 6d02b1461f041428c650413fe4f3fdec4721a110c6be7a2799e270fd6ac579c1.*

# Audit B of `NOTE-SMALL-LOSS-WHOLE-RANGE.md`: Sections 7 to 12 and the Appendix

30 December 2026.

**Result.** I found no mathematical error. Every step of Sections 7 to 12 and of the Appendix was re-derived twice, line by line. The most critical step (Proposition 8.3) was also derived in a second way, from a different theorem. The findings below are wording and half-sentences; none of them changes a step of the proof.

**Verdict for the part as a whole: VALID WITH MINOR FIXES.**

## 0. Object, scope, method

* Audited: `NOTE-SMALL-LOSS-WHOLE-RANGE.md` in its first version, 111466 bytes, sha256 `42f4a8dfadd259670e40688fa8b45acde2172982c2a336fcbdf39bd57c5ceb38`. Companion [R]: `NOTE-ALL-DIMENSIONS.md`, sha256 `ce8c91a6a04907b0ea5d341ef7984a7e01622efbdbe61cbff3aeefeee90253ea`. I checked both hashes.
* My part: Sections 7 to 12, Appendix.
* Taken as given: Lemmas 4.1 to 4.6, Proposition 5.1, Lemma 5.2, Proposition 6.1, Corollary 6.2, and [R, Part I, Theorem 1]. I read Sections 1 to 6 for the definitions and re-derived them quickly. I saw no error there, but this is not an audit of them.
* The given statements are used in my part exactly as they are stated, with their hypotheses satisfied. The hypotheses of [R, Part I, Theorem 1] hold in both uses, (2.8) and (H) for \(n=4\): take \(\rho=2^{-J}\), \(L=A_0=A\), \(\theta=c_\theta\).
* I did not look for other reports.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Proposition 7.1 | VALID |
| Lemma 7.2 | VALID |
| Lemma 8.1 | VALID |
| Lemma 8.2 with the Appendix | VALID |
| Proposition 8.3 | VALID |
| Proposition 9.1 and (9.1) to (9.4) | VALID |
| Lemma 10.1 | VALID |
| 10.2, typical planks, (10.1), (10.2) | VALID WITH MINOR FIXES (F1, wording) |
| Proposition 10.2 | VALID |
| Proposition 10.3 | VALID |
| Corollary 10.4 | VALID |
| Lemma 11.1 | VALID |
| Link (11.3) and conclusion (11.4) | VALID |
| Section 12, parameters and deduction of Theorem L from Sections 4 to 11 | VALID |
| **Sections 7 to 12 and Appendix together** | **VALID WITH MINOR FIXES** |

So Theorem L follows if Sections 2 to 6 and [R, Part I, Theorem 1] are correct.

## 2. Findings

**F1. Section 10.2, "The planks \(T\in\mathcal T(P)\) are unit cubes now."** This is not literally true. The map \(\mathcal A_P\) of 2.2 uses the corner of \(P\), the planks of 2.5 use the centre \(c_P\). In \(P\)-coordinates \(T=\{(x',t'):x'+t'(1,\dots,1)-u\in[-\frac12,\frac12)^d,\ t'-v\in[-\frac12,\frac12)\}\), a unit cube after a shear. Later only \(|T|=1\), \(\operatorname{diam}T\le C\) and disjointness are used, and these are true.
*Severity:* wording.
*Corrected text:* "The planks \(T\in\mathcal T(P)\) are now disjoint sets of volume 1 and diameter \(\le C\) (unit cubes after the shear \(x'\mapsto x'+t'(1,\dots,1)\))."

**F2. Definition (4.1) of \(L_0\), as used in 7.4 and 10.3.** \(L_0\) is the logarithm of a product, but the proofs use that single factors are small, for example \(CJ^2K_{q_-}\le2^{L_0}\). For this the other factors must not be small. \(K_q\ge1\) by definition. For the best constant \(\mathfrak D_{q_-}\) in (2.6) one only has \(\mathfrak D_{q_-}(0)\ge c(n,q_*)>0\) (test one wide bump).
*Severity:* cosmetic, a large \(C_\sharp\) absorbs it.
*Corrected text:* in (4.1) write \(\max(1,\max_j\mathfrak D_{q_-}(j))\) and \(\max(1,\max_j\mathfrak D'_{\mathsf q'}(j))\).

**F3. Section 11.2, definition of \(b\).** It is not said that a level with \(2^{b-y}\le c_12^{-w_1}T\) exists and that (9.2) can be applied to it.
*Severity:* half a sentence.
*Corrected text:* "Such levels exist: \(y\) is one, because \(a_i'-y-w_1-\log_2\frac1{c_1}\ge(1-\delta_5)u_i>0\). Moreover \(b\le a_i'\le y+t\), so (9.2) gives \(b^+-b\le4\eta t\)."

**F4. Proposition 9.1, last display.** By (9.1), \(\nu([0,J))\le(1+C\varepsilon)k_0\), so the terms \(\frac1{25}\) and \(\frac1{100}\) need the factor \(1+C\varepsilon\).
*Severity:* cosmetic.
*Corrected text:* \(\big(\rho_1+C\varepsilon+C\frac\varepsilon{\varepsilon'}+(1+C\varepsilon)(\frac1{25}+\frac1{100})\big)k_0<\frac12k_0\).

**F5. Appendix, "the hypothesis holds for the evolutions".** \(H_{jl}\) is assumed bounded and smooth, but its derivatives may be unbounded, so \(P'_s\partial_lH_{jl}=\partial_lP'_sH_{jl}\) needs a word.
*Severity:* half a sentence. In 8.3 all derivatives are bounded.
*Corrected text:* "The hypothesis is an identity of tempered distributions, \(P'_s\) commutes with constant coefficient derivatives on \(\mathcal S'\), and for \(s>0\) all terms are smooth functions."

**F6. Reference [R].** The first version cites [R] under an internal file name and with the hash of an earlier version (sha256 `27f84cbc...`). The file given to me is `NOTE-ALL-DIMENSIONS.md` (sha256 `ce8c91a6...`). The numbers agree there: Part I Theorem 1, Part I Lemma 6.1, Part II Proposition 3.1.
*Severity:* cosmetic. Update the name and the hash.

**F7. Notation.** \(T\) is a plank and also the radius in 8.3 and 11.2. \(P\) is a cube and also occurs in the operators \(P_\rho,P'_\varsigma\). The letter kappa is used for at least five things (\(\kappa,\kappa',\kappa'',\kappa_j,\varkappa\)). The level \(a\) and the exponent \(\mathsf a\) occur together in 8.3.
*Severity:* cosmetic. I suggest at least a new letter for the radius.

## 3. The check

The letters (a) to (h) here and in Sections 6 and 7 number groups of questions.

One fact controls the whole part. The number \(u\) of scales can be much larger than the drop \(\Delta(u)\). So a loss like \(2^{cu}\) or \(2^{cw_1}\) would be fatal, while powers of \(J\), \(C^N\), \(2^{C\lambda}\) and \(2^{CL_0}\) are harmless by (9.4) and (R1). I looked for a fatal loss in every step and found none.

### (a) Section 7

* *Prop 7.1 from Lemma 7.2.* Iteration gives \(S_a^2\le C\sum_bC_5^N\Xi_b+C^{N+1}2^{k(z)}m_P\). The last term is at most half of the lower bound. Chebyshev in \(L^2\) gives \(\beta^{-2}\), and \(N\cdot C^{2N}\le C^{N}\) with a new \(C\). \(\mu_b\) is non-increasing because the parent of a \(Q\) in \(\mathrm V\) lies in the slab with the same centre at level \(b\).
* *(7.1).* \(s\mapsto H_{(s)}(x,t)\) has the frequencies \(\eta-|\xi|^2\), which are \(O(2^{-2j_+})\) for \(F_Q\) and for each \(G_{Q'}\). So the reproducing formula at the scale \(2^{2j_+}\) is correct.
* *(7.2).* \(\partial_t|f|^2=2\operatorname{div}\operatorname{Im}(\bar f\nabla f)\) and \(-2c_Q\cdot\nabla|f|^2=2\operatorname{div}\operatorname{Im}(\bar f(-ic_Q)f)\). The multiplier \(i(\xi-c_Q)\) gives \(2^{-j}\), the derivative of \(p_\rho\) gives \(\rho^{-1}\). The weight \(\bar\kappa(t_I-s)\) does not depend on \(t\), so \(D_Q\) passes through the integral.
* *(7.3).* The kernel of \(U(r)\), after the translation by \(2rc_{Q'}\), is at most \(C(1+2^{-2j_+}|r|)^{d+1}p_\rho\) (integrate by parts \(d+1\) times). The factor \((1+R)^{2d+2}\) is absorbed by a large \(K\).
* *Telescoping.* \(\Psi\) is concave, so \(P_{\rho_i}u_i\le u_{i+1}\) by Jensen and \(P_{\rho_i}P_{\rho_i}=P_{\rho_{i+1}}\). The pointwise inequality for \(m_Q^{-1}|G_Q|^2\) is then preserved by the positive operators \(m_Q\mathcal W_Q\). The bound of the first sum by \(C_5Z_{b^+}\) needs \(2^{-2j}\ge4^{C_0}2^{-2j_+}\), which is true.
* *Sum over directions.* The bracket contains the weights \(m_Q\). With \(A=\rho|\omega|\), the cubes with \(l\le2^j|c_Q\cdot e-s|<l+1\) lie in two slabs of width at most \(2^{-j}\), so their mass is at most \(2\mu_b(P)m_P\). Then \(\min(1,A)^2\sum_l(1+2Al)^{-2}\le\min(1,A)^2(1+\frac1{2A})\le\frac32\). (7.4) needs \(2^j\rho\le2^{2j_+}\), which is true.
* *Integral in \(t\), numbers \(\mathsf N_Q\).* The restricted inequality is used for \(1<q=q_-<2\), after rescaling \(Q\), for the functions \((G_{Q'})_{(s)}\tilde\chi_I\). Their constant is \(A(n)\), and Lemma 2.2 applies. The sum over \(I\) of \((1+R)^C2^{2j_+}\bar\kappa(t_I-s)\) is bounded. Then \(H^{2-q}2^{k(b^+)(q-1)}=C2^{k(b)-(q-1)h(b)}\), for either sign of \(h(b)\).
* *Long cells.* I looked for a counterexample with \(b^+-y>2(b-y)\). There is none: the telescoping runs through all \(\rho\) between \(2^j\) and \(2^{j_+}\), and at each \(\rho\) the gain is the slab mass at width \(2^{-j}\). See Example 5 in Section 6.
* *Exponent \(q_*-\kappa\).* It comes out in Prop 10.2: \(-k(a)+(q_*-1)(k(y)-k(a))+k(y)=q_*(k(y)-k(a))\), and the slab mass gives \(-\kappa\Delta\).

### (b) Section 8 and the Appendix

* *Lemma 8.1.* \(V(\vartheta)\ge2^{-ud}\vartheta\) and \(V(1)\le1\). If \(V\) halved at each of the \(w=\lceil ud\rceil+2\) steps we would get \(V(\vartheta_w)<2^{-ud-2}\), against \(V(\vartheta_w)\ge2^{-ud}\cdot\frac14\). A slab of width \(\delta\) in \(\Pi\) lies in a parallelepiped of volume \(\le C_d\delta|\Pi|\le4C_d\delta V(\vartheta_{i+1})\), so it cannot have mass \(\ge\vartheta_{i+1}\). The product of the distances to the affine hulls, divided by \(d!\), is the volume. All correct.
* *Lemma 8.2, range of \(\mathsf a\).* \(\mathsf a(n-1)<1\) is needed and sufficient for \(\mathsf Q(x)\ge c_Q\sum x_l^2-C_Qx_j^2\). \(\mathsf Q\) itself can be negative; the proof does not use \(\mathsf Q\ge0\). For \(W=1-\epsilon\sum\varphi^2\in[\frac12,1]\), \(W(\alpha-\beta)\ge\frac12\alpha-\beta\) for \(\alpha,\beta\ge0\), as used in (A.1).
* *\(\mu_0\) does not depend on the functions.* First \(\epsilon=\epsilon(n,\mathsf a,C',C'')\), then \(\mu_0\); \(C'''\) enters only in the term \(C\varpi^2\).
* *Zeros of \(v_j\) and infinity.* The quotients are used for \(s>0\) only, where \(P'_sv_j>0\). The monotonicity is proved on the open interval with a cutoff; the derivatives are moved to the kernel, and \(\Psi\) is bounded. At \(s\to0\) Fatou's lemma is enough. Integrability of \(v_j\) is not needed.
* *Prop 8.3, number of parallelepipeds.* If a simplex is fat in \(\Pi\) and in \(\Pi'\), then \(\Pi,\Pi'\) are equivalent (ball of radius \(c/(d+1)\) around the barycentre). So the sets \(\mathsf F_X\) of non-equivalent \(\Pi_X\) are disjoint. The fixed measure \(\mathsf M^{\otimes n}\) has mass \(\le1\) and gives each of them at least \(c(1+u)^{-d}\beta^n\). This is (8.4). Transitivity of "equivalent" is not needed.
* *Loss in \(w_1\) and \(\beta\).* (8.1) and \(\tilde p_X\le C\beta^{-1}\mathsf M\) give the thickness \(2^{-w_1}\). \(\|L^{-1}\|\le C2^{w_1}\) is used twice: for the directions, \(|\zeta_Q-\zeta_l|\le\sqrt d\mu_1+C2^{w_1-u}\), and for the smallest radius \(\rho=c2^{-w_1}T\ge2^{b-y}\) in Lemma 5.2. The determinant of \(L\) cancels. So there is no factor \(2^{cw_1}\) in the result. The power of \(\beta^{-1}\) is \(n+n\mathsf a\le2n\).
* *No circle in the constants of 8.3.* \(C_9,c_2',C''\) depend on \(n\) only. Then \(\mu_1\) is chosen with \(4\sqrt d\mu_1\le\mu_0(n,\mathsf a,1,C'')\), then \(C_7\), then \(c_1\).
* *Localisation.* \(\varpi^2\varsigma=2^{-4u}T^2\le1\) is exactly the hypothesis \(T\le2^{2u}\). The planks have length \(2^{2u}\), so they are long tubes in a ball of radius \(T\).
* *Change to balls.* The sets \(\mathsf E\) are translates of one ellipsoid of diameter \(\le CT\); averaging over the translates that meet \(B\) is correct.

### (c) Section 9

* (R0): \(\nu([y_0,J))\le(\rho_1+C\varepsilon)k_0\). The levels within \(R_1\) of a point of \(\mathcal S\) have mass \(\le CR_1C_{\eta,\rho_0}\log(3+J)\le\varepsilon k_0\) for large \(J\).
* (R1): disjoint intervals, mass \(\le C\varepsilon\varepsilon'^{-1}k_0\).
* (R2): all intervals \([y_i,y_i+t_i)\) through \(x\) have the same special point \(p\). The \(y_i\) lie in \((x-\frac13(p-x),x]\) with gaps \(\ge\frac\delta4(p-x)\), so there are at most \(1+\frac4{3\delta}\le\frac2\delta\) (true for \(\delta\le\frac23\)). Mass \(\le\frac1{50}\nu\) for each \(\delta\).
* (R3): mass \(\le\frac1{100}\nu\).
* The bad levels have less than \(\frac12k_0\) together, and the total mass is \(\ge(1-C\varepsilon)k_0\). So one level with \(h(y)>0\) has all four properties at the same time.
* *Edges.* \(y=0\) needs no special care. Near \(J\) nothing can go wrong, since \(J\in\mathcal S\) and (R0) give \(y+4t\le J\) and \(4t\ge R_1\).
* (9.2) is Lemma 4.6 with \(r=4t\). (9.3) uses that \(\lambda\) contains \(2h^-\). (9.4) uses \(\lambda(\cdot)\ge L_0\) for each cell.

### (d) Section 10

* *Lemma 10.1.* The bad \(P\) for one \(z\) carry at most the part \(2^{-L_0}\) of \(e(y)\), and \(J2^{-L_0}<1\).
* *(10.1), (10.2).* \(\theta_*C_{10}=4\), so the exponent is \(3\lambda-4\lambda=-\lambda\).
* *Prop 10.2, which losses are compared with which drop.* The losses up to \(z\) are compared with \(\Delta(a-y)\), not with \(\Delta(z-y)\). This is correct. By the minimality of \(z\), \(\Delta(b-y)\le2\Delta(a-y)\) for \(a\le b<z\). By (R3) the last cell adds at most \(100\Delta(b-y)\). So \(\Delta(z-y)\le202\Delta(a-y)\), and (R1) gives \(\lambda(y,z]\le202\varepsilon'\Delta(a-y)\). In particular \(C^N\), with \(N\) up to \((\log J)^3\), is at most \(2^{C\varepsilon'\Delta(a-y)}\). The constants do not depend on the number of levels.
* *Prop 10.3.* The weight \(\vartheta\) lives at the scale \(R\ge2^{2(b-y)}\), so it is almost constant on the planks of all levels \(\le b\); this is the hypothesis \(2(b-y)\le a-y\). In (10.4) the cutoff \(\psi_{B'}\) changes the frequencies by \(R^{-1}\le2^{-2(w^+-y)}\). The sum over \(i\) converges, since \(\sqrt2<4q_-\). The last level is Lemma 5.2 for \(F_Q\), levels \(b<a\), radius \(R=2^{a-y}\).
* *Cor 10.4.* \(2(b-y)\le\frac{2u}3+8\eta t\le u-4\eta t\le a-y\) is exactly \(u\ge36\eta t\). The covering loses only \(2^n\).

### (e) Section 11

* *Lemma 11.1.* Fewer than \(I/\zeta\) of the \(M\ge I/\zeta\) values of \(m\) are bad, and \((1-\delta_5)^M\ge\frac12\).
* *All hypotheses of Prop 8.3 for every \(i<I\)*, with \(a=a_{i+1}\), \(u=a-y\), \(T=2^{a_i'-y}\), \(w_1=\delta_5u_{i+1}\):
  * \(T\le2^{u_i}=2^{2u_{i+1}}\le2^{2u}\).
  * \(u-w_1\ge(1-\delta_5)u_{i+1}\ge C_7\) for large \(R_1\).
  * \(b-y\ge(1-\frac{\delta_5}{100}-\frac{\delta_5}2-\frac{\delta_5}{50})u_i\ge(1-\delta_5)u_i\), hence \(b\ge a\); and \(b-y\le t\).
  * (8.1): the slab of width \(2^{-w_1}\) goes to level \(w\) with \(w-y\ge\frac12w_1\ge\delta't\). (6.5) and (R2) give the factor \(2^{-\kappa\delta'\Delta(t)/100+C\varepsilon'\Delta(t)}\), against \(\log\frac1{c_1\beta_a}\le C\varepsilon'\Delta(t)\). So \(\varepsilon'\le c\kappa\delta'\) is enough.
  * The lower bound for \(S_a^2\) on \(\mathsf Y_a\) is (10.2).
* *Covering.* \(2^{a-y}\le\frac12T\) holds because \(a_i'-a_{i+1}\ge(\frac12-\delta_5)u_i\ge1\).
* *Sum over \(i\).* It telescopes. The error is \(I(2\zeta+C\varepsilon')\Delta(t)\), and \(\Delta(t)\le200\Delta(u_0)\) by (R2) with \(\delta=\frac12\).
* *End of the chain.* Only \(|\mathsf Y|\le|\mathsf Y_{a_I}|\) and \(\Delta(u_I)\le(1-\kappa'')^{\lfloor I/2\rfloor}\Delta(u_0)\) are used. The second needs \(u_i\ge36\eta t\) for \(i\le I\), which follows from (11.1). \(\Delta(u_0)\ge h(y)>0\), so the division is allowed.

### (f) Section 12

* For \(\mathsf q'\to q(n-1)\), \(\mathsf a\to\frac1{n-1}\) the limit of \(5\gamma\) is \(\frac n2(q(n)-q_*)\) for \(4\le n\le6\) and \(3(q(n)-q_*)\) for \(n\ge7\). So \(\gamma>0\) is possible if and only if \(q_*<q(n)\).
* Exact values at \(q_*=q(n)\) (rational arithmetic, all \(4\le n\le40\), first lines shown):

| \(n\) | \(q(n-1)\) | \(q(n)\) | \(2q(n)\) | \(\kappa\) at \(q(n)\) | \(q(n)-\kappa\) | \(\frac n{n-1}\) |
|---|---|---|---|---|---|---|
| 4 | 2 | 5/3 | 3.33333 | 1/3 | 4/3 | 4/3 |
| 5 | 5/3 | 3/2 | 3.00000 | 1/4 | 5/4 | 5/4 |
| 6 | 3/2 | 7/5 | 2.80000 | 1/5 | 6/5 | 6/5 |
| 7 | 7/5 | 119/90 | 2.64444 | 7/45 | 7/6 | 7/6 |
| 8 | 119/90 | 1193/945 | 2.52487 | 113/945 | 8/7 | 8/7 |
| 9 | 1193/945 | 27593/22680 | 2.43325 | 1039/11340 | 9/8 | 9/8 |
| 10 | 27593/22680 | 40193/34020 | 2.36290 | 2393/34020 | 10/9 | 10/9 |

* *Order of the parameters.* \((\mathsf q',\mathsf a)\to I\to\zeta,\delta_5,\delta'\to\eta\to\rho_1,\rho_0\to\varepsilon'\to R_1,C_\sharp\to\varepsilon\to J\). I checked each condition against this order. There is no circle:
  * \(\eta\) depends on \(\delta_5,I\) only. \(\varepsilon'\) may depend on \(\delta'\) and \(I\).
  * \(\varepsilon\le c\rho_0\) and \(\varepsilon\le c\varepsilon'\) come after both. \(C_\sharp\) is fixed before \(\varepsilon\), so \(L_0\) is defined before \(J\) is chosen.
  * The constants \(C,c\) of Sections 9 to 11 depend on \(n,q_*,\mathsf q',\mathsf a\) only.
* *End.* (11.4) gives \(5\gamma\le\gamma+\gamma+\gamma\), a contradiction. The induction starts at \(n=4\) with \(q(3)=2\).

## 4. Second derivation of Proposition 8.3

It gives the endpoint exponent \(\mathsf a=\frac1{n-1}\). It does not use Lemma 8.2, the maximal set \(\mathcal B\) or the small cubes \(\varkappa\). It shares with the text only Step 1, Lemma 8.1, the comparison of a parallelepiped with a fat simplex, the thickness (8.3) and Lemma 5.2.

**Quoted theorem.** A. Carbery and S. I. Valdimarsson, arXiv:1205.6371v1, Theorem 1 with \(d=n\) (according to that paper first proved in Section 7 of J. Bourgain and L. Guth, arXiv:1012.3760): for families \(\mathcal T_1,\dots,\mathcal T_n\) of 1-tubes in \(\mathbb R^n\) and \(a_T\ge0\)
\[
\int\Big(\sum_{T_1,\dots,T_n}\prod_ia_{T_i}\chi_{T_i}\ e(T_1)\wedge\dots\wedge e(T_n)\Big)^{\frac1{n-1}}\le C_n\prod_i\Big(\sum_{T\in\mathcal T_i}a_T\Big)^{\frac1{n-1}} .
\]
Scale to tubes of radius \(\delta\) and let \(\delta\to0\). (The powers of \(\delta\) cancel. This is footnote 1 of the paper for finitely many directions.) Let \(Q\) run over a finite set, \(e_Q\in\mathbb R^d\times\{1\}\), and let \(g_Q\ge0\) be continuous, constant in the direction \(e_Q\), with compact support on \(\{t=t_0\}\). Then
\[
\int_{\mathbb R^n}\Big(\sum_{Q_1,\dots,Q_n}\prod_ig_{Q_i}\,|e_{Q_1}\wedge\dots\wedge e_{Q_n}|\Big)^{\frac1{n-1}}dX\le C_n\Big(\sum_Q\int_{\{t=t_0\}}g_Q\,dx\Big)^{\frac n{n-1}} .\tag{MK}
\]
The vectors \(e_Q\) need not be normalised: the integral of \(g_Q\) over \(e_Q^\perp\) is \(|e_Q|^{-1}\) times the integral over \(\{t=t_0\}\), and this cancels the factor \(|e_Q|\) in the wedge product.

**Step A.** As in the text, up to (8.3). For \(X\in\mathsf Y\) we have \(\Pi_X\), \(\mathsf F_X\) with \(\tilde p_X^{\otimes n}(\mathsf F_X)\ge c(1+u)^{-d}\) and \(\mathsf M^{\otimes n}(\mathsf F_X)\ge c(1+u)^{-d}\beta^n\).

**Step B (one simplex instead of a net).** For \(\xi=(\xi_1,\dots,\xi_n)\in([0,1]^d)^n\) let \(\Delta_\xi=\operatorname{conv}(\xi_1,\dots,\xi_n)\), \(g_\xi\) its barycentre and \(L_\xi=C(\xi_1-g_\xi,\dots,\xi_d-g_\xi)\). Then \(\Delta_\xi\subset\Pi_\xi:=g_\xi+L_\xi[-1,1]^d\) and \(|\det L_\xi|=c|\Delta_\xi|\). If \(\xi\in\mathsf F_X\) and \(C=C(n)\) is large, then \(\Pi_X\subset\Pi_\xi\) by the comparison in Step 2 of the text, so \(\|L_\xi^{-1}\|\le C2^{w_1}\) by (8.3). Always \(\|L_\xi\|\le C\). Put
\[
D_\xi(X)=\sum\Big\{\prod_iA_{Q_i}(X)\,|e_{Q_1}\wedge\dots\wedge e_{Q_n}|:\ Q_i\in\mathcal A_a(P),\ \overline{Q_i}\cap\Pi_\xi\ne\emptyset\Big\},\qquad e_Q=(-2c_Q,1).
\]
The wedge product is \(2^dd!\,|\operatorname{conv}(c_{Q_1},\dots,c_{Q_n})|\). Let \(\xi\in\mathsf F_X\). If \(Q_1\times\dots\times Q_n\) meets \(\mathsf F_X\), then in the coordinates of \(\Pi_X\) the centres \(c_{Q_i}\) differ by at most \(C2^{w_1-u}\le C2^{-C_7}\) from the vertices of a simplex of volume \(\ge c\). So the wedge product is \(\ge c|\Pi_X|\ge c|\Delta_\xi|\). Summing \(\prod_iA_{Q_i}(X)=\mathsf S(X)^n\prod_ip_X(Q_i)\) over these \(Q_i\) gives
\[
D_\xi(X)\ge c(1+u)^{-d}|\Delta_\xi|\,\mathsf S(X)^n\qquad(\xi\in\mathsf F_X).\tag{1}
\]
Let \(\mathcal H\) be the set of the \((X,\xi)\), \(X\in\mathsf Y\cap B\), with \(|\Delta_\xi|>0\), \(\|L_\xi^{-1}\|\le C2^{w_1}\) and (1). It is measurable, and its section at \(X\) contains \(\mathsf F_X\).

**Step C (one \(\xi\)).** Fix \(\xi\) with \(|\Delta_\xi|>0\), \(\|L_\xi^{-1}\|\le C2^{w_1}\), and let \(\mathcal H^\xi=\{X:(X,\xi)\in\mathcal H\}\). Let \(L=L_\xi\), \(Z=(L^{-1}(x+2tg_\xi),t)\), \(\mathsf E=\{|Z-Z_0|\le T\}\), \(\mathsf E'=\{|Z-Z_0|\le C'T\}\). So \(|\mathsf E|=c|\det L|T^n\). In the \(Z\)-coordinates \(e_Q\) becomes \((-2L^{-1}(c_Q-g_\xi),1)\), which is bounded for the \(Q\) in \(D_\xi\). By (8.2) and \(T\le2^{2u}\), \(A_Q\) is constant up to a factor \(C\) on segments \(\{X+re_Q:|r|\le T\}\). Hence with
\[
g_Q(X)=\frac1{2T}\int_{\mathbb R}(1_{\mathsf E'}A_Q)(X+re_Q)\,dr
\]
\(A_Q\le Cg_Q\) on \(\mathsf E\), and \(\int_{\{t=t_0\}}g_Q=\frac1{2T}\int_{\mathsf E'}A_Q\). (MK) gives
\[
\int_{\mathsf E}D_\xi^{\frac1{n-1}}dX\le C\Big(\frac1T\int_{\mathsf E'}\mathsf S\,dX\Big)^{\frac n{n-1}} .
\]
For fixed \(t\) average over balls of radius \(\rho=c2^{-w_1}T\ge2^{b-y}\), for which \(L^{-1}B_\rho\subset\{|z|\le T\}\). Lemma 5.2 gives \(\int_{\mathsf E'}\mathsf S\le C^{N+1}2^{k(b)}m_P|\det L|T^n\). On \(\mathcal H^\xi\) we have \(D_\xi\ge c(1+u)^{-d}|\det L|(c\beta2^{k(a)}m_P)^n\). Therefore
\[
|\mathcal H^\xi\cap\mathsf E|\le C(1+u)\,\beta^{-\frac n{n-1}}C^{2N}2^{-\frac n{n-1}(k(a)-k(b))}\,|\det L|^{\frac n{n-1}-\frac1{n-1}}T^n .
\]
The power of \(|\det L|\) is 1, so the right-hand side is \(C(1+u)\beta^{-n/(n-1)}C^{2N}2^{-\frac n{n-1}(k(a)-k(b))}|\mathsf E|\). The eccentricity of \(\mathsf E\) cancels. As \(\mathsf E\) has diameter \(\le CT\), the same bound holds with \(B\) in place of \(\mathsf E\), after averaging over translates.

**Step D (Fubini).** \(\mathsf M^{\otimes n}\) has mass \(\le1\). So
\[
c(1+u)^{-d}\beta^n\,|\mathsf Y\cap B|\le\int|\mathcal H^\xi|\,d\mathsf M^{\otimes n}(\xi)\le\sup_\xi|\mathcal H^\xi\cap B| ,
\]
\[
|\mathsf Y\cap B|\le C(1+u)^{d+1}\beta^{-n-\frac n{n-1}}C^{2N}2^{-\frac n{n-1}(k(a)-k(b))}|B| .
\]
Since \(n+\frac n{n-1}\le2n\), this is Prop 8.3 with \(\mathsf a=\frac1{n-1}\). \(\square\)

This also confirms the remark after Lemma 8.2. L. Guth's Theorem 2 (arXiv:0811.2251v2), which assumes that all determinants are \(\ge\theta\), can be used in the same way after Step 3 of the text. A version with a loss \(R^\epsilon\) would indeed not be enough, because \(u\) can be much larger than \(\Delta(t)\).

## 5. The chain from a second point of view

Write \(N(r)=|\mathsf Y_{y+r}|\) for \(r>0\) and \(N(0)=|\mathsf Y|\), and let \(o\) denote errors \(\le(2\zeta+C\varepsilon')\Delta(t)\).

1. Prop 8.3 and the covering: \(N(2r)\ge2^{n\mathsf a[\Delta(2r)-\Delta(r)]-o}N(r)\) for \(r=u_1,u_2,\dots,u_I\).
2. Prop 10.2: \(N(r)\le2^{(q_*-\kappa)\Delta(r)+o}N(0)\).
3. Prop 10.3 and the covering: \(N(r)\ge2^{\Delta(r)+(q_*-1)\Delta(r/3)-o}N(0)\).

2 and 3 give \((q_*-1)\Delta(\frac r3)\le(q_*-1-\kappa)\Delta(r)+o\), so \(\Delta\) decreases geometrically when \(r\) decreases. Summing 1 over the \(I\) scales then gives \(N(t')\ge2^{(n\mathsf a-\text{small})\Delta(t')}N(0)\). Comparison with 2 gives \(n\mathsf a\le q_*-\kappa+\text{small}\). This is (11.4). The number \(I\) is fixed before \(\zeta\) and \(\varepsilon'\), so \(I\cdot o\) is small compared with \(\Delta(t')\).

## 6. Sanity checks (g)

**Where the proof stops.** At \(q_*=q(n)\) we have \(q(n)-\kappa=\frac n{n-1}\) in the limit, so \(\gamma\le0\) in (12.1), and step 2 of 12.2 (choice of \(I\)) is impossible. For \(n\le6\) this is the critical exponent. Every other step still works there.

1. *All planks through one point (bush).* \(m_\theta=2^{-Jd}\), \(k(z)=d(J-z)\), \(\Delta(u)=du\), slab mass \(2^{-a}\) (so \(\kappa=\frac1d\)), \(|\mathsf Y|\approx1\), \(|\mathsf Y_a|\approx2^{na}\). At \(q=q_c=\frac{d+2}d\) all of the following are equalities:
   * Lemma 7.2: both sides are \(2^{k(b)+dJ+b}\).
   * Prop 10.2: \((q_c-\frac1d)da=na\).
   * Prop 8.3 with \(b=2a\), \(\mathsf a=\frac1d\): density \(2^{-na}\).
   * Prop 10.3 with \(b=\frac a2\): \(-da-\frac2d\cdot\frac{da}2=-na\).
   * (11.3).

   So \(\gamma=0\) at \(q_c\), as it must be. The method cannot give more than \(q_c\), and it does not claim more.
2. *One plank.* \(\Delta=0\). It is excluded by \(h(y)>0\).
3. *Paraboloid of lower dimension, \(\xi_1\approx0\).* \(\kappa=0\), \(\Delta(a)=(n-2)a\), \(|\mathsf Y_a|/|\mathsf Y|=2^{(n-1)a}\), so the ratio of exponents \(\frac{n-1}{n-2}\) is larger than \(\frac n{n-1}\). It is extremal for \(\frac n{n-2}=q_c(n-1)\). Since \(q_*<q_c(n-1)\), its total loss is comparable with \(k_0\), and Lemma 4.3(b) excludes it. No contradiction.
4. *Lattice exponential sums.* The main peaks are \(2^{Jd}\) separate bushes with the exponents of Example 1. The peaks with denominator \(2^r\) have \(k(z)=d(J-z-r)_+\); at \(p_c\) all \(r\) contribute equally (the known logarithm).
5. *Two stages, one long flat piece.* Let \(y=0\). Take \(2^{sd}\) coherent directions with separation \(2^{-s}\), then pieces \(G_Q\) that stay flat up to a level \(a>2s\) and drop only later. Counting energy alone would allow \(|\mathsf Y_a|=2^{q_c\Delta}|\mathsf Y|\), more than Prop 10.2 allows.
   * This cannot happen without loss. If all \(|G_Q|^2\) are large on the same set, and this set is a union of balls of radius \(\rho\), then by (7.2) it is almost invariant under translations of length \(2^j\rho\) in all directions \(e_Q\), where \(2^{-j}\) is the size of the \(Q\). So it contains larger balls. This goes on until the averages are \(\le C2^{k(z)}m_P\).
   * If instead only one ball per plank is rich, the loss is about \(a\), which is larger than \(\Delta=ds\) times a constant, and (R1) excludes it.
6. *\(n=3\) as a test for "proves too much".* With \(\mathsf q'\to3\) in \(\mathbb R^2\) the formula gives \(5\gamma=3-\frac32q_*\), with the zero \(q_*=2=q_c(3)\). This is the correct critical exponent. For the hyperbolic paraboloid in \(\mathbb R^3\) the argument does not start: the surface contains lines, and the slab estimate fails around them.

## 7. Numerical tests (h)

These are evidence only. No verdict depends on them.

* **Lemma 8.2, one Gaussian per function** (exact determinants, arbitrary anisotropic covariances, axes within \(\mu\) of \(e_j\), optimised). The supremum of the ratio of the two sides, without the constant 2:

| \(n,\mathsf a\) | \(\mu\le0.05\) | 0.1 | 0.2 | 0.4 | 0.8 |
|---|---|---|---|---|---|
| 3, 0.45 | 1.000 | 1.000 | 1.000 | 1.069 | 15.6 |
| 3, 0.49 | 1.000 | 1.000 | 1.019 | 1.216 | 34.3 |
| 4, 0.30 | 1.000 | 1.000 | 1.000 | 1.066 | 4.17 |
| 4, 0.33 | 1.000 | 1.0005 | 1.026 | 1.255 | 10.5 |

  The constant 2 holds for small \(\mu\) and fails for large \(\mu\), so the hypothesis \(\mu\le\mu_0\) is really needed.
* **Lemma 8.2, sums of Gaussian tubes** (quadrature, random start and local optimisation). \(n=3\), three tubes per function, \(\mathsf a=0.45\): largest ratio 0.998, 0.997, 1.001, 1.069, 1.278 for \(\mu=0,0.05,0.1,0.2,0.5\). \(\mathsf a=0.49\), \(\mu=0.05\): 1.004. \(n=4\), two tubes, \(\mathsf a=0.3\) and \(0.32\), \(\mu\le0.2\): at most 0.943.
* **Appendix.** The identities for \((\partial_s-\Delta')V\) and \((\partial_s-\Delta')\Psi\) agree to 14 digits on random explicit heat solutions for \(n=3\).
* **Lemma 8.1.** Log-uniform densities, isotropic and anisotropic, \(d=2,3\), \(u\le32\) (Monte Carlo): \((1+u)^d\) times the probability of a fat simplex (volume at least 0.003 of the box) is at least 3.7 in all cases. For the isotropic density it seems to stay bounded as \(u\) grows, so the power \((1+u)^{-d}\) has the right order there.
* **Prop 9.1.** 300 random and structured data sets: failing mass at most 0.0028 for (R2) (bound 0.02) and 0.0083 for (R3) (bound 0.01). A geometric sequence gives 0.0099 for (R3), so the bound \(\frac1{100}\) is almost attained.
* **Section 12.** Exact rational arithmetic for \(4\le n\le40\); see the table in 3(f).

## 8. Sources that I read for this audit

* A. Carbery, S. I. Valdimarsson, *The endpoint multilinear Kakeya theorem via the Borsuk-Ulam theorem*, arXiv:1205.6371v1 (29 May 2012): Theorem 1 and footnote 1.
* L. Guth, *The endpoint case of the Bennett-Carbery-Tao multilinear Kakeya conjecture*, arXiv:0811.2251v2 (2 July 2009): Theorems 1 and 2.
* J. Bourgain, L. Guth, *Bounds on oscillatory integral operators based on multilinear estimates*, arXiv:1012.3760v3 (25 March 2011): Theorem 6, a trilinear form with the wedge factor. For the \(n\)-linear form I rely on the statement in arXiv:1205.6371v1.

## 9. Limits of this audit

* The verdicts are for Sections 7 to 12 and the Appendix, given Sections 1 to 6 and [R, Part I, Theorem 1].
* I did not check priority or the credits in 13.3.
* The programs of the tests and their output are in `checks-small-loss/audit-b`.
* The numerical tests are small and are not part of any proof.
