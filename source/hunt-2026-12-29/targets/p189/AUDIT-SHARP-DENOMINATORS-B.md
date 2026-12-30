*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-SHARP-DENOMINATORS.md` (Theorems B and C with the table in Section 0, Sections 5 and 6, and the statements about the nonlinear equations in Section 7). The findings 1 to 4 are corrected in the published version; 5 and 6 are comments that ask for no change. sha256 of the original report: 60e236c80cab19def4d8b40ce4f58f68f7f41f202712b70ecbc11b4b27c74d7d.*

# Audit B of `NOTE-SHARP-DENOMINATORS.md`: the nonlinear equations

30 December 2026.
Object: `NOTE-SHARP-DENOMINATORS.md` in its first version, sha256 `b0f6f801848f3d751e7cc9a95720f70f6ecc004174193dd0122ab9cdc8c8d144`.
My part: Theorems B and C with the table in Section 0, Sections 5 and 6, and the statements about the nonlinear equations in Section 7.

## 1. Verdict

**The part as a whole: VALID.** I found no gap and no error. Theorems B and C follow from (0.4) and the companion notes in exactly the form in which they are stated.

Two things are taken for granted: Theorem A with (0.3) and (0.4), which the other auditor checks, and the companion notes [G], [M], [H], [O], [K], [E], which others have audited.

| Item | Verdict |
|---|---|
| Theorem B(i), with the sentences on the exceptional set and on the moments of \(t^*\) | VALID |
| Theorem B(ii) | VALID |
| Theorem B(iii), and the remark at the end of 5.3 | VALID |
| Sentence on the participation number | VALID |
| Theorem C | VALID |
| Table in Section 0 and the paragraph after it ([E], point masses) | VALID |
| 5.1, with (5.1) | VALID |
| 5.2 | VALID |
| 5.3 | VALID |
| 5.4 | VALID |
| Section 6 | VALID |
| Section 7, statements about the nonlinear equations and their credits | VALID |

## 2. Findings

None of these changes a statement or a proof. I recommend the small changes 1 to 4; 5 and 6 are comments.

1. **7.1, fourth bullet: "The same for the lattices of [K], if \(D=1\) and (H) holds."** The bullet before it speaks of unbounded support and includes Theorem B(iii). For the lattices of [K] the support must lie in \([2|\varepsilon|+c_0,B]\), and the note has no analogue of (iii) for them. Theorem C itself is stated correctly. *Seriousness:* wording. *Corrected text:* "Theorem C: for the lattices of [K] with \(D=1\), if (H) and \(\operatorname{supp}\varrho\subset[2|\varepsilon|+c_0,B]\) hold, the same bound for the maximum, and [K, Theorem 2] with the function \(v_c\) of Theorem B(ii)."
2. **Section 6, bullet on [K, Lemma 6](c).** Part (c) of that proof also uses \(Z+R+2\le L_0/2\) with \(Z=\lceil T\rceil\), \(L_0=\lceil T^2\rceil\). This is true, because \(R\le L^3\) and \(T=\mu^{-K/10}\) is larger than every power of \(L\). *Seriousness:* trivial omission. *Text:* add "and \(Z+R+2\le L_0/2\)".
3. **Section 6, bullet on [K, Section 6.2].** That section uses that \(K_j\) does not decrease (for \(T_{j+1}>T_j\)). It is true for the reason given in 5.2, but it is not repeated. *Seriousness:* trivial omission. *Text:* add "(\(K_j\) does not decrease, as in 5.2)".
4. **Theorem B(ii), "for almost every \(V\) there is \(C_V<\infty\)".** \(C_V\) also depends on \(p\), as [M, Theorem 1] says. Since \(p\) is fixed in (0.5), nothing is wrong. *Seriousness:* wording. *Text:* "for every \(p\) and almost every \(V\) there is \(C_V<\infty\), which depends on \(V,p,\varepsilon,\varrho\)".
5. **Comment on 5.2 and 5.4.** [H, (1.3)] is correct and correctly used, but it could be avoided. (5.1) with \(m=2\) and \(k=e_i-e_l\) gives \(|E_i-E_l|\ge R^{-2C_*}\). With \(\gamma_0=R^{-2C_*}\) the number \(1/\gamma_0\) is still bounded by a power of \(L\), and this is all that is used. Then (0.4), (LOC') and the independence with a common distribution are the only facts needed about the potential (see Section 4 below). No change is required.
6. **Comment on 7.1, "cannot be improved by this scheme".** This is an informal argument, and the text says so. I went through it again, and it is right as an informal argument. For bounded \(V\) eigenfunctions do not decay faster than exponentially, so \(r\ge cL\). The scheme needs \(R\ge2Kr\), and so \(\frac Rm\ge cL\). By the pigeonhole principle there is \(k\) with \(0<|k|_1\le m\) and a denominator of size at most \(\exp(-cm\log\frac Rm)\le\exp(-c'K\log L)\). A step of the scheme gains only if \(\kappa\ge\mu^p\). So \(K\le CL/\log L\) and \(\log T\le CL^2/\log L\).

## 3. Answers to the groups of questions (a) to (f)

### (a) All places where the sizes are used

I made this list from the companion notes before I compared it with the lists of the author. Sizes in 5.2: \(K=\lfloor c_0L/\log L\rfloor\), \(R\le\frac1{10}L^3\), \(\log\frac1\theta=K\lceil\log L\rceil L\), \(\ell\le8L^5\), \(\log T\approx\frac14KL\). Sizes in 5.4 and 6: \(\theta=s^{K+2}\), \(R\le L^3\).

| Place | What is used there | Why it is true now |
|---|---|---|
| [G, Lemma 6] | \(12mn\theta\le\min\{\kappa,\gamma_0\}\), \(R-2Kr\ge r\), \((2K+1)r\le\frac R2\) | \(\theta\) is smaller than every power of \(\mu\); \(R=8(K+1)r\) |
| [G, Lemma 7] | \(\ell\ge8(2R+1)\) | \(\ell=40R\lceil L^2\rceil\) |
| [G, Lemma 8] | \(n\mu\le1\), \(2(pK+1)=m\); the combinatorial factors are inside \(\Gamma=4(pK+1)\lvert\lambda\rvert n^{p+1}/\kappa\) | no condition on \(K\) |
| [G, Lemma 9(i)] | bounds for (G1), (G2) | \(6C(2R+1)^2R^{-10}\le R^{-5}\); \(\kappa=e^{-L/4}\le R^{-C_*m}\); \(p_0\le2R^{-5}\) |
| [G, Lemma 9(ii)] | \(L^2\le16R^2\), \((\ell+1)p_0\) small | \(R\ge L/4\); \((\ell+1)p_0\le CR^{-2}\) |
| [G, Lemma 9(iii)] | replaced by [H, (4.3)] | needs only \(e^{-gr}\le\theta^2\) and \(n^{1/2}\theta\le1\) |
| [G, Lemma 10], [H, 4(2)] | \(K\ge9\), \(pK+1\le L\), \(\theta\le\mu^K\), \(\gamma_0\ge L^{-C}\), \(K\lceil\log L\rceil-\frac K4-\frac1{16}>p+\frac12\) | \(\gamma_0\ge L^{-30/\alpha}\), \(K\to\infty\) |
| [G, 7.2], [H, 4(3)] | \(K_j\) monotone, \(\ell_j\), \(\log T_j\), \(\log\frac1{\theta_j}\) | \(x/\log x\) increases for \(x\ge e\); \(\ell_j\le8L_j^5\); \(\log\frac1{\theta_j}\ge4\lceil\log L_j\rceil\log T_j\); \(L_j^2/\log T_j\ge c\log L_j\to\infty\) |
| [G, Lemma 11], [H, 4(4)] | \(\mu^2T\to\infty\), \(r+1\le T^4\), \(r+2+\lfloor\frac\ell8\rfloor+R\le\ell\le\frac12T^2\), \(n\mu\le\frac18\), \(\theta(n\nu)^{1/2}\le(1-2^{-1/2})\mu^{1/2}\) | \(K\ge9\); powers of \(L\) against powers of \(\mu\) |
| [G, 7.4] | \(T_{j+1}\le T_j^2\) | true for large \(j\) |
| [G, 8.1] | \(n\le\mu^{-1/(32(p+1))}\), \(\lfloor\frac\ell8\rfloor+2r+1\le L^5\), \(6n^{3/2}\theta\le\frac34\mu^{p+1/2}\), \(\lvert\varepsilon\rvert\mathcal T\le T\) | small \(c\); (5.2); \(K\to\infty\); \(\log T\ge\frac{c_0}8L^2/\log L\) |
| [M, Prop. 1, (1.2)] | the list (5.3) of the object | see (d) |
| [M, (4.2)], [M, Lemma 2] | powers of \(L\); \((6R+3)p_0\to0\) | \(p_0\le R^{-3/2}\) |
| [M, after (4.5)], [M, Sect. 5] | \(A_3C_U\), \(10A_3\delta\le v_c\), \(\eta^{-1}\), \(C_D(R+1)\) | \(L^{3a+7}\); \(s^{K/2}\); \(L^{3a+7}\); \(L^4\) |
| [M, 4.3, 4.4] | bounds for \(X_*\), definition of \(C_V\), \(v_c\) between dyadic values | \(L^6\), \(i^6\); \(L-\log2\le\log\frac1{s_i}\le L\) |
| [K, Lemma 3] | \(L\le R\le L^2\), (G2) | now \(R\le L^3\); \(C_*m\log R\le3PC_*c_1L=\frac L8\) |
| [K, Lemma 4, (4.10)] | \(R-1-2Kr\ge r\), \(P+(K-1)(P-2)\le PK\); powers of \(L\) | \(R=8(K+1)r\); \(K\to\infty\) |
| [K, Lemma 5] | \(\delta T\le1\), \(\eta T\ge\mu^{-K/20}\), \(\frac1\eta\le C_Gn_1^{2+a}\) | (4.10) of [K], \(K\to\infty\) |
| [K, 6.2, Lemma 6, 6.3] | \(L_j^5\) becomes \(L_j^6\); \(\log T_j\le L_j^2\); \(K>20\); \(Z+R+2\le\frac{L_0}2\) | see Findings 2 and 3 |
| [K, 7.2 to 7.4] | \(3/a_R\le\eta_0\), \(CA_3\delta\le s^{K/6}\le v_c\), \(i^6\) | \(R\to\infty\), \(K\to\infty\) |

*Result.* The lists of the author contain every place. What is missing are the two trivial conditions in Findings 2 and 3. There is no circular choice: \(C_*\) is fixed first, then \(c_0\), \(K\), \(\theta\), \(r\), \(R\).

- *Are (LOC'), [H, (1.3)] and independence sufficient?* Yes, together with the common distribution and (0.4).
- *Is (T) used elsewhere for \(D=1\)?* No. It is used only in condition (E0) of [H, 3.2], that is, in the proof of [H, Proposition 3], which is no longer used. [H, Proposition 1(b)] has no moment condition. Since the removal of (T) rests on this, I also went through its proof ([H, Sections 1 and 2] and [E, Lemma 1(a)]) line by line. It is correct: the contraction constant in [E, Lemma 1(a)] does not depend on the energy, and only (H) is used.
- *Is the condition on the centres, or a lower bound of \(|k|_1\) against \(\log N\), or of \(R\) against \(m^2\log R\), used elsewhere?* No. Such conditions were needed only in order to apply the old propositions on small denominators. In the scheme itself the centres are used to localize the modes, and this rests on (LOC') and \(R=8(K+1)r\).

### (b) Section 5.2

- *Parameters:* correct. \(m\le4pK\), \(\log R\le3\log L\), so \(C_*m\log R\le12pC_*c_0L=\frac L4\).
- *Monotone:* \(K\to\infty\), and \(K\) does not decrease when \(\mu\) decreases.
- *Bad points:* \(\mathbb P(\mathfrak B_j)\le CT_j^4(\ell_j^4\theta_j^2+e^{-L_j^2})\le T_j^{-q}\) for every \(q\) and \(j\ge j(q,p)\). So the sums over \(j\) converge.
- *\(T_j\) against the box:* \(\ell_j\le8L_j^5\le\frac12T_j^2\).
- *End of the proof of (i):* \(\log t\ge cj^2/\log j\ge j\), so \(\log j\le\log\log t\) and \(j^2\le C\log t\,\log\log t\). \(C\) depends only on \(p,\varepsilon,\varrho\).
- *Moments:* \(\mathbb E(t^*)^b\le T_{j_1}^b+\sum_{j\ge j_1}T_{j+1}^b\,\mathbb P(\mathfrak B_j)<\infty\) for every \(b\), because \(T_{j+1}\le T_j^2\).
- *Exceptional set:* it is the complement of \(\{\)all \(H_\Lambda\), \(\Lambda\) finite, have simple spectrum\(\}\cap\bigcap_p\{\)only finitely many \(\mathfrak B_j^{(p)}\) occur\(\}\). It does not depend on \(p,\lambda,u(0)\).

### (c) Section 5.3

- *Probability:* \(n^4\le\mu^{-1}\) and \(KL\log L\ge\frac{c_0}2L^2\), so the exceptional probability is at most \(e^{L}(C_{\rm loc}e^{-c_0L^2}+e^{-L^2})\). This is much smaller than \(1/\mathcal T(s)\).
- *Range of \(X\):* \(2s^{-c}+2\ell+1\le\mu^{-1/(32(p+1))}\) for small \(c\).
- *Uniformity:* the event is defined by \(V\), \(p\), \(s\) and \(\lfloor X\rfloor\) alone. So it is the same for all solutions, and the remark (one event for all \(X\le s^{-c}\)) is correct.

### (d) Section 5.4

- *List (5.3):* \(p_0\le R^{-5}+6Cn^{-3}+C_{\rm loc}n^4\theta^2\le R^{-3/2}\) and \(\frac{16}gK^2L\le R\le\frac{40}gK^2L\le L^3\). Correct.
- *\(C_0\):* \(A_3C_U\le CR^{2+a}\le L^{3a+7}\). The value \(C_0=3a+8\) also absorbs \(i^6\) and the reduction to \(\varepsilon=1\).
- *Speed:* \(10A_3\delta\le s^{K/2}\le v_c(s)\) for \(c\le\frac{c_0}4\).
- *Fixed scale:* \((4L^2+4)(2L^3+1)\le L^6\).
- *\(C_V\):* \(2R_i+1\le3i^3\), and \(\frac{y+i^6}{3i^3}\ge\frac13\sqrt y+\frac16i^3\). So \(\mathbb P(C_V>y)\le Ce^{-\sqrt y/3}\) as before.
- *Between dyadic values:* the bound \(\log\frac1{s_i}\ge\frac12\log\frac1s\) of [M, 4.4] would give only \(\Theta(s_i)\ge\frac14\Theta(s)\). The author correctly uses \(\log\frac1{s_i}\ge L-\log2\), which gives the factor \(\frac13\).

### (e) Section 6

- *Square roots:* after the reduction to \(\varepsilon=\pm1\) we have \(c_0\le H_\Lambda\le B+2\), so the last statement on (0.4) applies. The set \(\{|k|_1=m\}\) is invariant under permutations and changes of sign. The energy current is not gauge invariant, so all \(k\) are needed, and (6.1) covers all of them.
- *Choice of \(c_1\):* \(C_*m\log R\le3PC_*c_1L=\frac L8=\log\frac1\kappa\). Correct.
- *Places of [K]:* complete, up to the trivial Findings 2 and 3.

### (f) Statements

- *Quantifiers and constants:* in (i) and in the bound for the maximum in Theorem C the constant \(C\) does not depend on \(\lambda\) (or \(G\)), \(u(0)\) and \(V\); only \(t^*\) does. (ii) holds for all \(t\in\mathbb R\), and (iii) for \(|t|\le\mathcal T(s)\) with a fixed \(X\). Negative times follow from \(\bar u(x,-t)\). All this is what the proofs give.
- *Hypotheses on the data:* (i) needs only \(u(0)\in\ell^2\), \(u(0)\ne0\). The last formula in (ii) needs a finite second moment and \(|\lambda|^{1/p}\nu\le s_0\). Theorem C has the hypotheses of [K, Theorems 1 and 2].
- *Table:* every entry is correct. I derived rows 3 and 4 again from row 2, see the end of Section 4.
- *Removed conditions:* for \(D=1\) the moment condition (T) of [H], the factor \(\log m\) of [O], and the hypotheses "bounded density" and "compact support" of [O] are indeed removed. As 7.1 says, the factor \(\log m\) and the last two hypotheses were left open in [O, 5.2].

## 4. A second derivation of the lower bound for the maximum

**What is used.** (0.4) in the form (5.1); (LOC'); the \(V_x\) are independent with a common distribution. Step 2 is the scheme of [DGHH] in the form of [M, Lemma 1], the weights in step 4 are those of [K, Section 6], and step 5 is the argument of [G, Lemma 11](a), (b). So the method is not new. But the route differs from Section 5.2 of the object. There is no normal form on a large box, and there are no clusters of bad points. [G, Lemmas 6, 7, 9 and 10], the rest of [G, Lemma 11] and [H, (1.3)] are not used. All constants were computed anew.

**Step 0. Sizes.** As in 5.1 let \(\varepsilon=1\); this changes \(t\) by a constant factor. For neighbours \(x,y\) put \(\mathcal J_{x,y}=2\operatorname{Im}(\bar u(x)u(y))=-\mathcal J_{y,x}\). Then \(\partial_t|u(x)|^2=\mathcal J_{x,x+1}+\mathcal J_{x,x-1}\). Let \(C_*\ge1\) be the constant in (5.1), \(L=\log\frac1\mu\), and

\[ \begin{gathered}K=\Bigl\lfloor\frac{c_0L}{\log L}\Bigr\rfloor,\quad c_0=\frac1{48pC_*},\quad m=2pK+2,\quad\kappa=\mu^{1/4},\quad\theta=\mu^{K+2},\quad r=\Bigl\lceil\frac2g(K+2)L\Bigr\rceil,\\ R=8(K+1)r,\quad n=2R+1,\quad\gamma=R^{-2C_*},\quad\mathsf T=\mu^{-K/4},\quad Z=\lceil\mathsf T\rceil .\end{gathered} \]

These numbers depend only on \(\mu,p,\varepsilon,\varrho\) (\(g\) is the rate in (LOC')). "For small \(\mu\)" means \(\mu\le\mu_0(p,\varepsilon,\varrho)\); if \(\lambda,\nu\) or \(u(0)\) occur in the inequality, \(\mu_0\) may depend on them, too. For small \(\mu\) we have \(\frac{16}gK^2L\le R\le\frac{40}gK^2L\le L^3\), so \(\log R\le3\log L\), \(m\le4pK\) and

\[ C_*m\log R\le12pC_*K\log L\le\tfrac L4,\qquad\text{that is}\qquad\kappa\le R^{-C_*m}. \tag{D}\]

\(K,n,\frac1\gamma\) are at most powers of \(L\). \(\mathsf T\) and \(\frac1\theta\) are larger than every power of \(\frac1\mu\), because \(K\to\infty\).

**Step 1. Good points.** Let \(E_i,\varphi_i\) (\(1\le i\le n\)) be the eigenvalues and real normalised eigenvectors of \(H\) on \(\Lambda_R(b)\), and let \(x_i\) be the first point at which \(|\varphi_i|\) is maximal. The point \(b\) is *good* if

- (L) \(|\varphi_i(y)|\le\theta\) for all \(i\) and all \(y\in\Lambda_R(b)\) with \(|y-x_i|\ge r\);
- (G) \(|E_i-E_l|\ge\gamma\) for \(i\ne l\);
- (N) \(|\sum_ik_iE_i|\ge\kappa\) for \(0<|k|_1\le m\).

By (5.1), used with \(2\) and with \(m\), and by (D), (G) or (N) fails with probability at most \(2R^{-5}\). By (LOC'), outside an event of probability at most \(C_{\rm loc}n^4e^{-gr}\le C_{\rm loc}n^4\theta^2\) we have \(|\varphi_i(x)\varphi_i(y)|\le\theta^2\) whenever \(|x-y|\ge r\). With \(x=x_i\) and \(|\varphi_i(x_i)|\ge n^{-1/2}\) this gives \(|\varphi_i(y)|\le n^{1/2}\theta^2\le\theta\). So \(p_0=\mathbb P(b\text{ is not good})\le R^{-2}\) for small \(\mu\). The event depends only on \(V\) in \(\Lambda_R(b)\).

**Step 2. The current through one bond.** Let \(b\) be good, \(b'=b\pm1\), and \(|u(y,t)|^2\le\mu\) for \(|y-b|\le R+1\) and \(t\in I\). Let \(m_b=\sum_{|y-b|\le R+1}|u(y)|^2\), so \(m_b\le\bar\mu:=(2R+3)\mu\le1\). *Claim: there is a polynomial \(U_b\) in the values of \(u,\bar u\) on \(\Lambda_R(b)\) such that on \(I\), for small \(\mu\),*

\[ |U_b|\le C_Um_b,\qquad\Bigl|\mathcal J_{b,b'}+\frac{dU_b}{dt}\Bigr|\le\delta m_b,\qquad C_U=\frac{4n}\gamma,\quad\delta\le\mu^{K/2}. \tag{1}\]

*Equations.* Let \(a_i=\sum_{y\in\Lambda_R(b)}\varphi_i(y)u(y)\). Then \(\sum_i|a_i|^2\le m_b\) and \(i\dot a_i=E_ia_i+h_i+e_i\) with

\[ h_i=\lambda\sum_{y\in\Lambda_R(b)}\varphi_i(y)|u(y)|^{2p}u(y),\qquad e_i=\varphi_i(b-R)u(b-R-1)+\varphi_i(b+R)u(b+R+1). \]

*Construction.* Let \(\mathcal N_j=\{i:|x_i-b|\le(2j+1)r\}\). We have \(\mathcal J_{b,b'}=-i\sum_{i,l}\bigl(\varphi_i(b)\varphi_l(b')-\varphi_l(b)\varphi_i(b')\bigr)\bar a_ia_l\). Let \(J_0\) be the part with \(i,l\in\mathcal N_0\). If \(i\notin\mathcal N_0\), then \(|\varphi_i(b)|,|\varphi_i(b')|\le\theta\), so \(|\mathcal J_{b,b'}-J_0|\le4n^{1/2}\theta m_b\). Let \(f_k=\sum_ik_iE_i\). If \(c_{\alpha\beta}\) are the coefficients of \(J_j=\sum c_{\alpha\beta}a^\alpha\bar a^\beta\), let \(U_j\) have the coefficients \(-ic_{\alpha\beta}/f_{\alpha-\beta}\), and

\[ J_{j+1}=\sum_i\bigl(-i\,\partial_{a_i}U_j\,\tilde h_i+i\,\partial_{\bar a_i}U_j\,\tilde h_i^*\bigr). \]

Here \(\tilde h_i\) is the part of \(h_i\) with all modes in \(\mathcal N_{j+1}\), and \(*\) exchanges \(a\) and \(\bar a\). \(J_j\) and \(U_j\) have degree \(pj+1\) in \(a\) and in \(\bar a\) and contain only modes in \(\mathcal N_j\).

*No division by zero.* \(J_0^*=-J_0\). If \(J_j^*=-J_j\), then \(c_{\alpha\alpha}=0\), \(U_j^*=U_j\) because \(f_{-k}=-f_k\), and \(J_{j+1}^*=-J_{j+1}\). For \(\alpha\ne\beta\) and \(j\le K\) we have \(0<|\alpha-\beta|_1\le2(pj+1)\le m\), so \(|f_{\alpha-\beta}|\ge\kappa\). For \(j=0\) even \(|f_{\alpha-\beta}|\ge\gamma\).

*Identity.* The linear part of the equations gives \(\frac d{dt}a^\alpha\bar a^\beta=-if_{\alpha-\beta}a^\alpha\bar a^\beta\). So with \(U_b=\sum_{j=0}^KU_j\)

\[ \mathcal J_{b,b'}+\frac{dU_b}{dt}=(\mathcal J_{b,b'}-J_0)+J_{K+1}+\sum_{j=0}^KG_j, \tag{2}\]

where \(G_j\) is the expression for \(J_{j+1}\) with \(h_i-\tilde h_i+e_i\) in place of \(\tilde h_i\).

*Sizes.* Let \(\|F\|\) be the sum of the moduli of the coefficients. For \(F\) of degree \(pj+1\) in \(a\) and in \(\bar a\) we have \(|F|\le\|F\|\bar\mu^{pj}m_b\). Since \(\sum_i|\varphi_i(y)|\) and \(\sum_y|\varphi_i(y)|\) are at most \(n^{1/2}\),

\[ \|J_0\|\le2n,\quad\|U_0\|\le\frac{2n}\gamma,\quad\|\tilde h_i\|\le|\lambda|n^{p+1},\quad\|J_{j+1}\|\le2(pj+1)|\lambda|n^{p+1}\|U_j\|,\quad\|U_{j+1}\|\le\frac{\|J_{j+1}\|}\kappa . \]

Let \(\Gamma=2(pK+1)|\lambda|n^{p+1}\bar\mu^p/\kappa\). As \(p-\frac14>\frac12\), \(\Gamma\le\mu^{1/2}\) for small \(\mu\). So \(|U_j|\le\frac{2n}\gamma\Gamma^jm_b\) and \(|J_{K+1}|\le\frac{2n}\gamma\Gamma^{K+1}m_b\), and the first bound in (1) follows. If \(i\in\mathcal N_j\) and \(l\notin\mathcal N_{j+1}\), then \(|x_i-x_l|>2r\), so \(|\varphi_i(y)|\le\theta\) if \(|y-x_i|\ge r\), and \(|\varphi_l(y)|\le\theta\) if \(|y-x_i|<r\). The first \(y\) contribute at most \(2|\lambda|n\theta m_b^{1/2}\) to \(|h_i-\tilde h_i|\), the others at most \((2p+1)|\lambda|n\theta m_b^{1/2}\). So \(|h_i-\tilde h_i|\le(2p+3)|\lambda|n\theta m_b^{1/2}\). For \(i\in\mathcal N_K\) we have \(|b\pm R-x_i|\ge R-(2K+1)r\ge r\), so \(|e_i|\le2\theta m_b^{1/2}\). Adding all terms in (2),

\[ \delta\le4n^{1/2}\theta+\frac{2n}\gamma\Gamma^{K+1}+8(pK+1)\frac n\gamma\bigl((2p+3)|\lambda|n+2\bigr)\theta\le\mu^{K/2}. \]

**Step 3. Density of good points.** Fix \(z\in\mathbb Z\). For \(b\) in one residue class modulo \(n\) the boxes \(\Lambda_R(b)\) are disjoint, so the events "\(b\) is good" are independent. The probability that at least half of the first \(N\) points of a class on one side of \(z\) are not good is at most \(2^Np_0^{N/2}\le(2/R)^N\). Let \(k=\lceil L^{5/2}\rceil\), and let \(\mathcal E_z\) be the event that this happens for some class, some side and some \(N\ge k\). Then

\[ \mathbb P(\mathcal E_z)\le4n\,(2/R)^k\le e^{-k}. \]

Outside \(\mathcal E_z\) each of the intervals \((z,z+d]\) and \([z-d,z)\) contains at least \(d/2\) good points, for every \(d\ge kn\). Moreover \(kn\le L^6\).

**Step 4. A maximum of size \(\mu\) lives long.** *Claim: suppose that \(\mathcal E_z\) does not occur, \(t_1\le t_2\le t_1+\mathsf T\), \(|u(z,t_1)|^2=\mu\), and \(|u(x,t)|^2\le\mu\) for \(|x-z|\le Z+R+1\), \(t_1\le t\le t_2\). Then \(M(t_2)\ge\mu L^{-8-6C_*}\) for small \(\mu\).*

Let \(\mathcal A\) be the set of good \(b\) with \(0<|b-z|\le Z\), and let \(\mathfrak t(x)\) be the number of points of \(\mathcal A\) between \(z\) and \(x\), \(x\) included. Let

\[ W_x=e^{-\eta\mathfrak t(x)},\qquad S(t)=\sum_xW_x|u(x,t)|^2,\qquad\eta=\frac1{48(2R+3)C_U}. \]

Then \(W_z=1\), and \(W\) changes only at the points of \(\mathcal A\). Let \(b'\) be the neighbour of \(b\) on the side of \(z\). Then

\[ \frac{dS}{dt}=-(e^\eta-1)\sum_{b\in\mathcal A}W_b\,\mathcal J_{b,b'}. \]

(For \(|x-z|\ge Z\) the weight is constant on each side. The mass on a half-line changes only by the current through its end, also for unbounded \(V\), because \(\mathcal J_{x,x+1}\) is bounded by \(\nu\) and tends to 0 for \(|x|\to\infty\). So only finitely many currents occur.) We integrate with (1). We have \(e^\eta-1\le2\eta\), and \(W_b\le2W_y\) for \(|y-b|\le R+1\), and every \(y\) belongs to at most \(2R+3\) of these intervals. With \(S_*=\max_{[t_1,t_2]}S\) and \(\delta\mathsf T\le1\le C_U\), for \(t\in[t_1,t_2]\),

\[ |S(t)-S(t_1)|\le4\eta(2R+3)(2C_U+\delta\mathsf T)S_*\le12\eta(2R+3)C_US_*=\tfrac14S_* . \]

Hence \(S_*\le\frac43S(t_1)\) and \(S(t_2)\ge\frac23S(t_1)\ge\frac23\mu\). On the other side, by step 3, \(\mathfrak t(x)\ge\frac12(|x-z|-kn)_+\) for \(|x-z|\le Z\), and \(\mathfrak t(x)\ge\frac Z2\) for \(|x-z|>Z\) (note \(Z\ge kn\) for small \(\mu\)). So

\[ \tfrac23\mu\le S(t_2)\le M(t_2)\Bigl(2kn+1+\frac4\eta\Bigr)+\nu e^{-\eta Z/2}. \]

Here \(\frac1\eta=192(2R+3)nR^{2C_*}\le L^{7+6C_*}\) and \(\frac{\eta Z}2\ge\mu^{-K/8}\). So the last term is at most \(\frac\mu6\), and the claim follows.

**Step 5. The maximum is not too far away.** Let \(L_0=\lceil\mathsf T^2\rceil\). One of the shells \(\{2lL_0\le|x|<(2l+2)L_0\}\), \(1\le l\le\lceil\mathsf T\rceil\), has at time 0 a mass of at most \(\nu/\mathsf T\). For this \(l\) let \(X=(2l+1)L_0\le\mathsf T^4\) and \(\chi(x)=(1-||x|-X|/L_0)_+\). Then \(|\frac d{dt}\sum\chi^2|u|^2|\le4\nu/L_0\), so for \(0\le t\le\mathsf T\) the sum is at most \(5\nu/\mathsf T\), and

\[ |u(x,t)|^2\le\frac{20\nu}{\mathsf T}<\mu^2\qquad\text{if }\bigl||x|-X\bigr|\le\tfrac{L_0}2, \]

because \(K\ge9\). Suppose that \(M(t_2)<\mu^2\) for some \(t_2\in[0,\mathsf T]\). For small \(\mu\), \(\max_{|x|\le X}|u(x,0)|^2\ge\mu\). Let \(t_1\) be the last time before \(t_2\) at which \(\max_{|x|\le X}|u(x,t)|^2=\mu\), and let the maximum be attained at \(z\). Then \(|z|<X-\frac{L_0}2\) by the bound in the shell, and \(Z+R+1\le\frac{L_0}2\), so \(|u|^2\le\mu\) for \(|x-z|\le Z+R+1\) on \([t_1,t_2]\). If \(\mathcal E_z\) does not occur, step 4 gives \(M(t_2)\ge\mu L^{-8-6C_*}\ge\mu^2\), a contradiction. Hence:

*If \(\mu\le\mu_1(p,\varepsilon,\varrho,\lambda,u(0))\), and no \(\mathcal E_z\) with \(|z|\le\mathsf T^4\) occurs, then \(M(t)\ge\mu^2\) for \(0\le t\le\mathsf T\).*

**Step 6. All scales.** The probability that some \(\mathcal E_z\) with \(|z|\le\mathsf T^4\) occurs is at most \((2\mathsf T^4+1)e^{-L^{5/2}}\). Since \(\log\mathsf T=\frac14KL\le\frac{c_0}4L^2/\log L\), this is at most \(\mathsf T^{-q}\) for every \(q\) and small \(\mu\). Let \(\mu_j=2^{-j}\). By the Borel–Cantelli lemma, for almost every \(V\) and every \(p\) this happens only for finitely many \(j\). The events depend only on \(p,j,V\), so the exceptional set does not depend on \(p,\lambda,u(0)\). So there is \(j_2=j_2(V,p,\lambda,u(0))\) with \(M(t)\ge2^{-2j}\) on \([0,\mathsf T_j]\) for all \(j\ge j_2\).

Let \(t\ge\mathsf T_{j_2}\), and let \(j\ge j_2\) be the smallest number with \(\mathsf T_j\ge t\). As \(K_j\) does not decrease, \(\log t\ge\log\mathsf T_{j-1}\ge cj^2/\log j\ge j\) if \(j_2\) is large. So \(\log j\le\log\log t\), \(j^2\le C\log t\,\log\log t\), and

\[ M(t)\ge2^{-2j}\ge\exp\bigl(-C'(\log t)^{1/2}(\log\log t)^{1/2}\bigr), \]

where \(C'\) depends only on \(p,\varepsilon,\varrho\). For \(t<0\) take \(\bar u(x,-t)\). \(\square\)

**Where the denominators enter.** Only in (D). If the denominators require \(\log\frac1\kappa\ge C\beta(m,R)\), then (D) becomes \(C\beta(m,R)\le\frac L4\). This fixes \(K\), and \(\log\mathsf T\) and \(\log\frac1{v_c}\) are of the order \(KL\). The rows of the table follow:

| \(\beta(m,R)\) | \(K\), up to constants | \(KL\), row 4 | \(-\log M(t)\), row 3 |
|---|---|---|---|
| \(m\log R\) (object) | \(L(\log L)^{-1}\) | \(L^2(\log L)^{-1}\) | \((\log t)^{1/2}(\log\log t)^{1/2}\) |
| \(m\log m\log R\) ([O]) | \(L(\log L)^{-2}\) | \(L^2(\log L)^{-2}\) | \((\log t)^{1/2}\log\log t\) |
| \(m^2\log R\) ([G], [M]) | \(L^{1/2}(\log L)^{-1/2}\) | \(L^{3/2}(\log L)^{-1/2}\) | \((\log t)^{2/3}(\log\log t)^{1/3}\) |
| \(m^2(\log R)^2\) ([H]) | \(L^{1/2}(\log L)^{-1}\) | \(L^{3/2}(\log L)^{-1}\) | \((\log t)^{2/3}(\log\log t)^{2/3}\) |

## 5. Numerical checks (evidence, not proof)

- **Scheme for (0.5).** The identity of the scheme for the current through one bond was computed with 60 digits for \((R,p,K)=(1,1,1),(1,1,2),(1,1,3),(1,2,1),(2,1,1),(1,2,2)\) and random data. Error at most \(3\cdot10^{-61}\); the resonant coefficients are 0 up to \(4\cdot10^{-61}\); \(J_j^*=-J_j\) holds.
- **Scheme for [K].** The energy current identity [K, (1.3), (4.1)] for a general \(G\) with all monomials of degree 3 and 4, and the identity in the proof of [K, Lemma 4] (\(R=2\), \(K=1,2\)), hold up to \(3\cdot10^{-16}\). The resonant coefficients vanish up to \(5\cdot10^{-17}\).
- **Sizes.** All inequalities between the parameters in 5.2, 5.4, 6 and in Section 4 above were tested on a grid up to \(L=10^9\) for several values of \((C_*,g,\alpha,p)\). On the grid they hold for all \(L\) beyond a value between \(10^3\) and \(2.4\cdot10^5\), which depends on these constants. For smaller \(L\) it is mostly \(K\) that is still too small.
- **Denominators.** For \(N=3,\dots,9\), \(m=4,\dots,8\) and five distributions, \(\log(1/\min)\) divided by the logarithm of the number of vectors has a median between 0.38 and 0.75, for the \(E_i\) and for the \(E_i^{1/2}\). The largest value was 3.2. For a potential with two values exact resonances occur (16 per cent of the samples for \(N=7\), \(m=4\)). So (H) cannot simply be dropped in (0.4), as the note says.
- **Simple examples.** I found no contradiction for \(\lambda=0\), for data at one point, for \(t=0\), for \(X=0\), and for data with large nonlinear energy (there \(M\) stays away from 0). For constant \(V\) we have \(E_1+E_N=E_2+E_{N-1}\), so (0.4) fails, but (H) is violated.

## 6. Literature and credits

Searched on 30 December 2026: arXiv (by words and by authors), Hexagon, Crossref, and the papers that cite [DGHH], [DHP], [CSZ] or [MSWZ] (lists of Semantic Scholar, for [CSZ] also OpenCitations). **I found no equal or better bound for the maximum, and none for the second moment for all times, at fixed hopping and for general data.** The credits for the nonlinear part in 7.2 and 7.3 are correct. The journal data of [CSZ], [DGHH], [DHP] and [Huv] agree with Crossref.

- [DGHH], arXiv:2502.02344v1 (4 February 2025), Theorem 1: \(M(t)\ge\exp(-2(\ln t)^{3/4})\) for chains without linear hopping. Remark 2 there treats a chain of the type of (0.5), also without linear hopping. This is weaker and about other models. The scheme and the way from it to a bound for the maximum are theirs, after [Huv] (arXiv:1203.3587v5, 16 April 2014) and [DHP] (arXiv:2308.11243v2, 2 January 2025), as the note says.
- [MSWZ], arXiv:2612.26818v1 (16 December 2026), Theorem 1.1: let \(V_x\) be uniform on \([0,1]\), \(p=1\), and let \(\epsilon=\varepsilon_1+\varepsilon_2\) be small (hopping plus nonlinear coefficient). With probability at least \(1-\epsilon^{\alpha/3}\), all solutions with \(\|q(0)\|_{H_1}\le1\) satisfy \(\|q(t)\|_{H_1}\le11\|q(0)\|_{H_1}\) for \(|t|\le\exp(|\ln\epsilon|^2/(6000\ln|\ln\epsilon|))\), where \(\|q\|_{H_1}^2=\sum_j(1+j^2)|q_j|^2\). In this regime and for these times it is sharper than Theorem B(ii), because there is no additive term. It says nothing about fixed hopping or about all times. 7.2 describes it correctly.
- [CSZ], arXiv:2006.04332v2 (19 November 2020), Theorem 1.2, for the same equation and potential and for all \(q(0)\in\ell^2\): if the mass in \(|j|>j_0\) is less than \(\delta\) at time 0, then with probability at least \(1-\epsilon^{\alpha/2}\) the mass in \(|j|>j_0+N\) is less than \(2\delta\) for \(|t|\le\delta\exp(|\ln\epsilon|^2/(200\ln|\ln\epsilon|))\), with \(N=(\ln\epsilon/(200\ln|\ln\epsilon|))^2\). So the sentence that this shell is thinner than \((\log\frac1s)^5\) is correct.
- arXiv:2008.10171 (Cong and Shi) claimed that the second moment grows more slowly than \(t^\kappa\) for small coefficients. The authors withdrew it (v2, 6 March 2023); [M, 7.3] says so.
- For data with large nonlinear energy and bounded \(V\) the maximum stays away from 0 (Kopidakis, Komineas, Flach, Aubry, arXiv:0710.2621v1, 13 October 2007). [G, 9.2], to which 7.1 refers, says so.

## 7. What I did not check

- The proofs of Theorem A, (0.3), (0.4) and Corollaries 1 and 2 (Sections 1 to 4), and the credits for the linear part. They belong to the other auditor.
- The companion notes in full. I read the sections that are used here: [G, 0, 1, 5 to 9], [M, 0 to 5], [H, 0 to 5], [K, 0 to 7], [O, 0, 3.4, 4, 5], and in [E] Lemma 1(a) and the statement of the theorem. I compared every quotation with its source; all are exact.

The programs are in `checks/sharp-denominators-audit-b`.
