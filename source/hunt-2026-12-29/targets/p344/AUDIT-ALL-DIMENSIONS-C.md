*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-ALL-DIMENSIONS.md` (Part II). The findings are corrected in the published version. sha256 of the original report: f517b66ddd421217744f6831a430083e96fbcc07a14a77e2de3a3ce5f7e2afcb.*

# Audit of `NOTE-ALL-DIMENSIONS.md`: Part II

30 December 2026.

**Object.** `NOTE-ALL-DIMENSIONS.md` in its first version, 107413 bytes, sha256 `35933828cd0fc23ca0cd1dea225952c9ccf1950aee0fc646eaef3da03c51adca` (checked). Audited: the complete Part II (II.0 to II.9, lines 773 to 1097). Part I was not audited. No proof in Part II uses Part I (checked); Part I occurs only in comparisons in II.0 and II.8.

"l." means a line of this first version. As in the text, \(d=n-1\) and \(p_c=\frac{2(n+1)}{n-1}=\frac{2(d+2)}d\).

## 1. Verdict

**Part II as a whole: VALID WITH MINOR FIXES.**

Theorems A and B are correctly proved, with constants that do not depend on the number of scales. I checked the proofs line by line several times, derived the central step a second time without Proposition 3.1 (Section 5), and tried to break the statements numerically (Section 6). I found no mathematical gap.

What must be changed:

* Three statements claim more than is proved: the summary of Theorem A in II.0 (W1), a sentence on the constant in II.8 (W2), and the constant in Corollary D (D1).
* One comparison with the literature is false as written (W5).
* One claim of novelty must be withdrawn: for \(p=2\) the weighted inequality (3.1) is the dual form of a known inequality (C1). The description of Du's method should be corrected (C4).

I did not find Theorem A or Theorem B in the literature.

| Item | Verdict | Remark |
|---|---|---|
| 2.1 sub-sums, 2.2 rescaling, 2.3 (i)-(iii) weights | VALID | |
| 2.4 quotation of Bourgain-Demeter | VALID | compared with arXiv:1403.5335v3 |
| Lemma 2.1 | VALID | |
| Proposition 3.1 | VALID | the comparison in l. 911 is not part of it; see W5 |
| Corollary 3.2 | VALID | |
| Proposition 4.1 | VALID | |
| Theorem A | VALID | |
| Theorem B | VALID | |
| Sharpness of the power (l. 827, 1060-1062) | VALID | for every \(2<r\le\infty\) |
| Corollary C | VALID WITH MINOR FIXES | W4: the case \(p=2\); which decomposition |
| Corollary D | VALID WITH MINOR FIXES | D1: \(C\) depends on \(r\), and on \(\beta\) for irrational tori |
| Corollary E | VALID | |
| Remark (general functions) | VALID | cosmetic: take \(\hat\varphi\ge0\) |
| II.0, II.8, II.9 and the comparison in l. 911 (text and credit) | VALID WITH MINOR FIXES | W1-W3, W5-W7, C1-C6 |
| **Part II as a whole** | **VALID WITH MINOR FIXES** | |

## 2. Points that needed special care

### (a) The statements

**Is Theorem A empty or trivial for some \(\gamma\)?** No, for no \(\gamma\in(0,1]\).

* *Not empty.* \(m\equiv1\) satisfies \(\mathrm{NC}(C(d),1)\), hence \(\mathrm{NC}(C(d),\gamma)\) for all \(\gamma\le1\). For \(\gamma>1\) and large \(J\) only \(m\equiv0\) would satisfy the condition, because about \(1/u\) slabs of relative width \(u\) cover \(Q\). So \(0<\gamma\le1\) is the right range.
* *Not trivial.* The constant majorant \(m\equiv\max_\theta\|f_\theta\|_p^2\) is always admissible. So for every \(\gamma\) Theorem A contains the lossless inequality \(\|\sum f_\theta\|_p\le CN^{1/2}\max_\theta\|f_\theta\|_p\), \(N=\#\mathcal D_J\).
* *Size of the class.* For \(d=1\), \(\gamma=1\), NC implies \(\max m\le C_0N^{-1}\sum_\theta m(\theta)\), so Theorem A is then equivalent to this \(\ell^\infty\) inequality. For \(d\ge2\), \(\gamma=1\) the class is larger (for example densities \(|x-x_0|^{-a}\) with \(a<d-1\)).
* *What is excluded.* If \(m(Q)>0\) for \(Q\in\mathcal D_i\), then \(Q\) contains at least \(C_0^{-1}b^{(J-i)\gamma}\) caps with \(m>0\). So with \(m=\|f_\theta\|_p^2\) the theorem says nothing about few caps or about families in a hyperplane.

**Is the power of \(\rho\) in Theorem B sharp for every \(r\)?** Yes, for all \(2<r\le\infty\) and \(2\le p<p_c\). The proof in II.7 is correct. If small \(L,A\ge1\) are prescribed, use \(\psi(\epsilon\rho^2X)\) with a small \(\epsilon\).

**Does Theorem B follow from known results?** With a factor \(\delta^{-\varepsilon}\), yes: it is Bourgain-Demeter plus Hölder, and the exponent is known to be sharp up to \(\delta^{-\varepsilon}\) (T. Yang, see C3). Without loss, not by any standard argument that I know:

1. *Interpolation.* For \(r\ge2\) the sharp exponent is \(e=\max\{d(\frac12-\frac1r),\,d(1-\frac1r)-\frac{d+2}p\}\). As a function of \((\frac1p,\frac1r)\) this is the maximum of two affine functions that agree exactly on the line \(p=p_c\). So a chord from a point with \(p<p_c\) to a point with \(p>p_c\) lies strictly above \(e\) and loses a power. A chord that ends at \(p=p_c\) keeps the loss \(\delta^{-\varepsilon}\). Chords from the triangle inequality (\(r=1\)) also lie strictly above \(e\). So interpolation never extends the range \(p<p_c\) in which a lossless estimate is known.
2. *Epsilon removal.* The known arguments treat exponential sums and only exponents above the critical one (Bourgain-Demeter-Guth, arXiv:1512.01565v3, Section 5; Killip-Visan, arXiv:1409.3603v1, Theorem 1.1; for tori also Bourgain-Demeter, arXiv:1403.5335v3, Section 2.2). Let \(p<p_c\) and \(|f_\theta|\approx1\) on a ball of radius \(\rho^{-2}\). The critical estimate with loss then controls only the set where \(|F|\ge N^{\frac12+\varepsilon'}\), but the main contribution comes from \(|F|\approx N^{1/2}\). The range between these two needs another idea; here it is II.4.
3. *Submultiplicativity.* \(D_{J+J'}\le CD_JD_{J'}\) for the decoupling constants is compatible with logarithmic growth of \(D_J\).
4. *Bilinear or multilinear restriction.* These are \(L^2\)-based bounds. Passing to \(\ell^2L^p\) on balls of radius \(R=\rho^{-2}\) costs \(R^{-\frac12+n(\frac12-\frac1p)}\), which is bounded only for \(p\le\frac{2n}{n-1}\). This is inside the range of Part I.
5. *Special cases.* \(n=2\) is contained in Du's theorem (\(p<6\)). \(n=3\), and \(n\ge4\) with \(p<\frac{2(n-1)}{n-2}\), are contained in the author's own Theorem 1 (not audited here). The new range is \(n\ge4\), \(\frac{2(n-1)}{n-2}\le p<p_c\), as II.8 says.

### (b) II.2

Correct. \(\mathcal A\) maps the weights \(w_\theta\) exactly to \(w_{\tilde\theta}\). The hypotheses of Bourgain-Demeter are satisfied in Lemma 2.1. The argument of Coifman-Rochberg type is in II.6(3) and is also correct, with a complete proof for the dyadic maximal function.

### (c) II.3

The induction is correct. (3.2) has the same constant \(C_\varepsilon\) at every step, because the rescaled family is again of type \(\Theta_{L,A}\) with the original \(L,A\). The numbers \(i\) add up to \(j-1\). At most \(1+\log_2j\) steps cost \(C_\varepsilon^{1+\log_2j}\), a power of \(j\), which is absorbed. So \(C_\varepsilon\) in (3.1) is uniform in \(j\). The case \(2\le p<p_c\) uses only Hölder with the exponents \(\frac{p_c}{p_c-p},\frac{p_c}p\) and Minkowski in \(\ell^{p/2}\). Corollary 3.2 is correct.

### (d) II.4

Correct. The decisive point: \(F_\tau\) is supported in the neighbourhood of thickness \(b^{-2J}\), not \(b^{-2j}\), of the paraboloid. Therefore (4.1) holds for *all* \(|\omega|\ge b^{-J}\), and no sum over frequency scales occurs. The exponent \(\alpha_q\) is reached in all cases: for \(q>2\) with the second endpoint \(s_1=2(q-1)>q\), for \(q<2\) with \(s_1=\frac2{3-q}\in(1,q)\); for \(q=2\) one even has \(\frac12\) instead of \(\alpha_2=\frac14\).

### (e) II.5

There is no telescoping sum and no sum over scales. The proof is a contraction \(B_J^p\le C_*+\frac12B_{J-j_0}^p\) with *one fixed* \(j_0\). The loss \(b^{j\eta p}=b^{j\gamma\alpha_qq/2}\) is beaten by the gain \(b^{-j\gamma\alpha_qq}\) of Proposition 4.1. The order of the choices is
\[
(n,p,b,L,A,C_0,\gamma)\to\alpha_q\to\eta=\tfrac{\gamma\alpha_q}4\to\varepsilon=\tfrac{\eta(p_c-p)}2\to C_\eta\to j_0\to C_* ,
\]
so nothing is used before it is chosen. The absorption is allowed because \(B_J\le b^{Jd/2}<\infty\). There is no hidden dependence on \(J\): \(B_J\) and \(B_{J-j_0}\) are defined with the same \(L,A,C_0,\gamma\), and sub-cubes inherit (NC) with the same constants because it is assumed at all scales.

### (f) II.6

\(m=(Mg)^{1/s}\), \(s=\frac r2\), satisfies \(\mathrm{NC}(C_0(d,r),1-\frac2r)\) with \(C_0\) independent of \(J\). For \(r=\infty\) the constant majorant satisfies \(\mathrm{NC}(C(d),1)\). Both are correct.

### (g) II.7

Sharpness, C, D and E are correct up to W4 and D1. In E the exponent is \(\gamma=\frac{-\log(1-|D|^{-k})}{k\log b}\); it lies in \((0,1]\) because \(|D|\ge2\).

### (h) II.8, II.9

Not every sentence is supported, and the credit is not complete; see Section 3. The search is described in Section 7.

### (i) Numerical tests

All are consistent with Theorem B and Corollary D; see Section 6.

## 3. Findings

None of them touches a proof, and no theorem changes. "Must be changed" means: false, or not proved, as it stands.

### 3.1 False or too strong statements

**W1. II.0, l. 783-784. Must be changed.** "*ℓ² decoupling holds without any loss if the numbers \(\|f_\theta\|_p^2\) have a majorant which does not concentrate ...*". Every family has such a majorant, namely a constant. So the sentence claims lossless \(\ell^2\) decoupling for all families, which II.8 calls open. (The summary at the top of the file is correct.)
*Corrected:* "If the numbers \(\|f_\theta\|_p^2\) have a majorant \(m\) which does not concentrate in neighbourhoods of hyperplanes (power decay, at all scales), then \(\|\sum f_\theta\|_p\le C(\sum m(\theta))^{1/2}\) without any loss. In particular, \(\ell^2\) decoupling holds without loss if the numbers \(\|f_\theta\|_p^2\) themselves do not concentrate, or if \(\sum m\le C\sum\|f_\theta\|_p^2\)."

**W2. II.8, l. 1081. Must be changed.** "*The constant in Theorem B tends to infinity as \(r\to2\).*" This is true of the constant given by the proof. For the best constant \(C(r)\) (fixed \(n,p,L,A\)) one has: \(\liminf_{r\to2}C(r)<\infty\) if and only if \(\ell^2\) decoupling holds without loss for this \(n,p\) (let \(r\to2\) for fixed \(J\); conversely Hölder). So the sentence asserts a negative answer to the question of Bourgain and Demeter. It is false for \(n=2\) (Du) and, by Part I, for \(p<\frac{2(n-1)}{n-2}\).
*Corrected:* "The constant given by the proof tends to infinity as \(r\to2\). Whether the best constant stays bounded is exactly the \(\ell^2\) question."

**D1. Corollary D, l. 833-839. Must be changed.** By the convention in l. 851-852, \(C\) depends only on \(n,p,b,L,A\) unless something else is indicated, and nothing is indicated. So the statement claims a constant uniform in \(r>2\), which would give the lossless \(\ell^2\) estimate. For irrational tori the constant must depend on \(\beta\) (let \(\beta\to0\) with \(a\equiv1\): the left side tends to \(\|\sum_ke^{ik\cdot x}\|_{L^p(\mathbb T^d)}\approx N^{d(1-\frac1p)}\), which is larger than \(N^{d/2}\) for \(p>2\)), and the time interval must be stated. Both appear only in the proof.
*Corrected:* "... there is \(C=C(d,p,r)\) such that ... For the phases \(k\cdot x+t\sum_i\beta_ik_i^2\), \(\beta_i>0\), the same bound holds in \(L^p(\mathbb T^d\times[0,1])\) with a constant that also depends on \(\beta\)."

**W5. II.3, l. 911. Must be changed; not used anywhere.** "*for \(p=2\) it contains the refined decoupling theorem of [GIOW, Theorem 4.2]*". This cannot be literally true. In the printed form the tubes have length about \(R^{1+\delta}\) and must lie in \(B_R\); and if the dimensions are corrected, but packets may be essentially supported in \(2T\) while the multiplicity is counted with \(T\), the statement is false: Singh-Singh, arXiv:2608.28711v1, Theorem 1.1 and Proposition 2.1. I checked the counterexample by hand (left side about \(R^{1/2}\), right side about \(R^{1/3+\delta/6+\varepsilon}\)). For the correct form one also needs a larger decay exponent \(N_0\) than \(n+1\), because otherwise the tails of the tubes that miss a cube are not negligible.
*Corrected:* "For \(p=2\), and with \(N_0\) in 2.3 chosen large depending on \(\delta\) (the proof works for every \(N_0\ge n+1\)), it implies refined decoupling in the form where the multiplicity is counted with tubes fattened by \(R^\delta\) (Demeter, arXiv:2002.09525, Theorem 1.4; cf. [GIOW, Theorem 4.2])."
*Proof of the corrected sentence* (packets of height about \(h\)): on a cube that meets at most \(M\ge1\) fat tubes, \(S^2\le C(M+R^{\frac{n-1}2-\delta(N_0-n)})h^2\le C'Mh^2\) if \(N_0\ge n+\frac{n-1}{2\delta}\). Then (3.1) with \(p=2\) gives, on the union of these cubes, \(\int|G|^{p_c}\le C(Mh^2)^{\frac{p_c}2-1}R^\varepsilon\sum_\tau\|G_\tau\|_2^2\le CR^\varepsilon M^{\frac{p_c}2-1}\sum_T\|G_T\|_{p_c}^{p_c}\).

### 3.2 Precision (minor)

**W3. II.0, l. 789.** Bourgain-Demeter is not used "at one fixed scale". For the one fixed \(j=j_0\) it is used at the scales \(b^{-i}\), \(i=\lceil j_0/2\rceil,\dots\), of Proposition 3.1, and the choice of \(j_0\) needs (3.1) with \(C_\varepsilon\) uniform in \(j\).
*Corrected:* "used only at boundedly many scales; besides this only standard facts are used (Mikhlin, Riesz-Thorin, half-space multipliers)."

**W4. Corollary C, l. 829-831, 1064-1065.** (i) For \(p=2\) one has \(r=p=2\), which Theorem B excludes; add "for \(p=2\) this is Plancherel's theorem". (ii) \(f=\sum_\theta f_\theta\) holds for a partition into cubes, not for the finitely overlapping cover of [BD]. For that cover choose a partition \(C'_\theta\subset C_\theta\), write \(f=\sum_\theta1_{C'_\theta}(D_x)f_\theta\), and use the half-space multipliers as in Lemma 2.1. (iii) The splitting into \(2^d\) parts is not needed.

**W6. II.8, l. 1081-1082.** "*The proof gives no information when, at most scales, a fixed small power of the mass (or more) lies in a thin neighbourhood of a hyperplane*". This says less than is proved: a fixed power \(b^{-j\gamma}\) is exactly what Theorem A allows.
*Corrected:* "The proof gives no information when, at most scales \(b^{-j}\), the mass in some \(Cb^{-j}\)-neighbourhood of a hyperplane is at least \(b^{-o(j)}\) times the total mass."

**W7. II.0, l. 786-787.** "*a loss can only come from families whose mass concentrates near hyperplanes*". This is right, even in a strong sense, but it should be said precisely.
*Corrected:* "If the quotients \(\|\sum f_\theta\|_p/(\sum\|f_\theta\|_p^2)^{1/2}\) of a sequence of families tend to infinity, then for all \(u_0>0\) and \(\lambda<1\) all but finitely many of these families have a cube \(Q\) of side at least \(b^{-J}/u_0\) in which more than the fraction \(\lambda\) of the mass \(\sum_{\theta\subset Q}\|f_\theta\|_p^2\) lies in a slab of relative width \(u_0\)."
*Proof.* Let \(\kappa_Q(u)\) be the largest fraction of \(m(Q)\) in a slab of relative width \(u\) (half-width \(ub^{-i}\) for \(Q\in\mathcal D_i\)). Suppose \(\kappa_Q(u_0)\le\lambda\) for all \(Q\in\mathcal D_i\) with \(b^{-(J-i)}\le u_0\), that is, for all cubes of side at least \(b^{-J}/u_0\). Let \(b^{-(J-i)}\le u\le u_0\), and let \(l\) be the largest integer with \(b^lu\le u_0\). In each \(Q'\in\mathcal D_{i+l}(Q)\) the slab has relative width \(b^lu\le u_0\), so it contains at most \(\lambda m(Q')\). The \(Q'\) that it meets lie in the slab of relative width \(Mu\), \(M=1+\sqrt d\,b/u_0\). Hence \(\kappa_Q(u)\le\lambda\,\kappa_Q(Mu)\). Iteration gives \(\mathrm{NC}(C_0,\gamma)\) with \(C_0,\gamma\) depending only on \(u_0,\lambda,b,d\), and then Theorem A with \(m=\|f_\theta\|_p^2\) bounds the quotients. \(\square\) (For measures this self-improvement is the remark after Definition 1.1 in Baker-Khalil-Sahlsten, arXiv:2407.16699v3.)

**Cosmetic.** l. 827 "Section 7" is II.7; l. 1065 "the remark in Section 1" is in II.1. In II.6(3) say \(h_Q=0\) for \(Q=[0,1)^d\). In the Remark (l. 846-849) take \(\hat\varphi\ge0\); then \(\|\varphi\|_\infty=\varphi(0)=1\) and the constant is really the same. II.0 announces Theorem A for \(2\le p\), II.1 states it for \(2<p\).

### 3.3 Credit

**C1. II.3 (heading), II.9, l. 1091-1092. Must be changed.** "*New here: ... the weighted inequality (3.1)*" and "*We did not find (3.1) ... in the literature*". For \(p=2\), (3.1) is the dual form of the inequality of Carbery-Iliopoulou-Wang, arXiv:2302.11877v3, Theorem 4.1, which they call "essentially a reformulation of the refined decoupling theorem". In the notation of II.3, with \(R=b^{2j}\) and up to tails, it reads
\[
\int|G|^2w\le C_\varepsilon R^\varepsilon\Big(\int S^2w^\kappa\Big)^{\frac1\kappa}\big(\|G\|_2^2\big)^{1-\frac1\kappa},\qquad\kappa=\tfrac{n+1}2=\big(\tfrac{p_c}2\big)'.
\]
With \(w=(|G|/S)^{p_c-2}\), both \(\int|G|^2w\) and \(\int S^2w^\kappa\) are equal to \(I=\int|G|^{p_c}S^{-(p_c-2)}\). Hence \(I\le C_\varepsilon R^\varepsilon I^{1/\kappa}(\|G\|_2^2)^{1-1/\kappa}\), which is (3.1). Hölder's inequality gives the converse. See also Carbery-Li-Pang-Yung, arXiv:2510.04345v2, Theorems 2.1 and 2.2. For \(2<p<p_c\), (3.1) also follows from refined decoupling with fattened tubes by dyadic pigeonholing: in the notation of Section 5, Step 1, one has \(\int_{Y_M}|G^{(\mathrm{group})}|^{p_c}S_B^{-(p_c-p)}\le Cb^{Cj\delta_0}R^\varepsilon X\) and \(X\le Cb^{Cj\delta_0}(\sum_\tau\|G_\tau\psi_B\|_p^2)^{p/2}\).
*Corrected:* "New here: the complete proof of Theorems A and B; the majorant form of Theorem A and the deduction of Theorem B from it; Corollary E; a short proof of (3.1) without wave packets and pigeonholing. For \(p=2\), (3.1) is, up to rapidly decreasing tails, the dual form of [Carbery-Iliopoulou-Wang, Theorem 4.1], which is equivalent to refined decoupling."
The name "weighted refined decoupling" is already used for a different kind of estimate (Du-Ou-Ren-Zhang, arXiv:2309.04501v1).

**C2. II.3, II.9. Should be added.** The induction in the proof of Proposition 3.1 (decoupling at scale \(R^{1/2}\) on small cubes, parabolic rescaling, \(R\to R^{1/2}\)) is the induction of [GIOW]. It goes back to the refined Strichartz estimates of Du-Guth-Li and Du-Guth-Li-Zhang, as Demeter, arXiv:2002.09525v1, Section 1, explains.

**C3. II.1, II.9. Should be added.** Theorem B with a factor \(\delta^{-\varepsilon}\), and the sharpness of its exponent up to \(\delta^{-\varepsilon}\), are known: T. Yang, arXiv:2404.17748v3, Theorems 4 and 8; more generally Guo-Oh-Zhang-Zorin-Kranich, arXiv:2011.09451v2.

**C4. II.9, l. 1089. Should be changed.** "*high-low method (... used for \(n=2\) without loss by Du)*". Du (arXiv:2612.14426v1, Section 1.1) names high-low only as the method of Guth-Maldague-Wang. He describes his own proof as "pruning ideas from [GMW] with a telescoping argument inspired by [LY]".
*Corrected:* "used for \(n=2\) by Guth-Maldague-Wang (arXiv:2009.07953) with a logarithmic loss; for \(n=2\) and \(p<6\) Du removed the loss with pruning ideas from that paper and a telescoping argument inspired by Li-Yung (arXiv:2609.33949)". Guth-Solomon-Wang also needs a reference.

**C5. II.1. Should be added.** (NC) is the discrete form of a known condition: "absolutely decaying" measures (Kleinbock-Lindenstrauss-Weiss; read in Das-Fishman-Simmons-Urbański, arXiv:1504.04778v5, Definition 1.1), or "uniformly affinely non-concentrated" measures (Khalil, arXiv:2305.00527v3, Section 1.2; Baker-Khalil-Sahlsten, arXiv:2407.16699v3, Definition 1.1). Khalil also says there that a large class of dynamically defined measures, including self-conformal ones, is known to have this property under irreducibility hypotheses; this is the background of Corollary E.

**C6. II.7, II.9. Optional.** Next to Corollary D: the lossless \(\ell^2\) results on tori listed in Section 7. Next to Corollary E: decoupling for Cantor sets of caps on the parabola with \(\varepsilon\)-loss (Chang-de Dios Pont-Greenfeld-Jamneshan-Li-Madrid, arXiv:2012.11458v2, Theorem 1.1; Demeter-Fu, arXiv:2605.24109v1). The sentence about LITERATURE_CHECK.md refers to an internal file that I could not find. A reader cannot check it, so omit it.

### 3.4 The remaining sentences of II.8 and II.9

* "Settled" is supported (the constants depend on \(r\), respectively on \((C_0,\gamma)\)).
* "Not settled" is right relative to Part I.
* "The endpoint is not touched ... No explicit constants" is right.
* The bullet on \(n=2\), \(n=3\) and the new range is right: Du's Theorem 1.1 covers \(J\)-families; the rest is relative to Part I. "Independent of those results" is right.
* The credit to Du and Zhang agrees with the introduction of [GIOW].
* The attribution of the \(A_1\) property to Coifman and Rochberg is right as far as I know; I did not have the paper.

## 4. Line-by-line verification

**2.1.** \(|\xi-c_\tau|\le Lb^{-J}+\sqrt d\,b^{-j}\le L_1b^{-j}\) and \(Ab^{-2J}\le Ab^{-2j}\).

**2.2.** \(\xi-c_\theta=s(\tilde\xi-c_{\tilde\theta})\), \(\eta-|\xi|^2=s^2(\tilde\eta-|\tilde\xi|^2)\), \(\det\mathcal A=s^{d+2}\).

**2.3.**
* (i) \(1+|X|_\tau\le(1+|X+Z|_\tau)(1+|Z|_\tau)\) and \(|Z|_\tau\le Cb^{-j}|Z|\).
* (ii) \(\eta'=\eta-|\xi|^2+|\xi'|^2\), so \(|\eta'|\le(A+L^2)b^{-2j}\). \(\hat\Phi=\hat\varphi(b^j\xi',b^{2j}\eta')=1\) on \(\Theta(\tau)\).
* (iii) \(\tilde x+2\tilde tc_{\tilde\theta}=s(x+2tc_\theta)\). The Jacobian cancels the normalisation of \(w\).

**Lemma 2.1.** For \(b^i\ge8(L'+A')\): \(\delta<1\), \(|\xi_l|\le\frac18+\frac18\), and the vertical distance to the paraboloid is at most \(\delta\). On \(\operatorname{supp}\hat f\) the restriction to \(\theta\) is multiplication by \(1_{C_\theta}(\xi)\). Half-space multipliers are bounded on \(L^{p_c}\) since \(1<p_c<\infty\). The overlap is bounded in both directions, and \(\delta^{-\varepsilon}\le b^{2i\varepsilon}\).

**Proposition 3.1.**
* \(\mathfrak D(j)<\infty\): correct.
* (3.3): \(b^{-j}|Y-X_Q|\le Cb\,h_Q(Y)\), because \(\lambda\le b^{j+1}\).
* (3.4): the Fourier support of \(G_\kappa\psi_Q\) lies in \(\Theta_{L',A'}(\kappa)\) with \(L'=L_1+1\), \(A'=A+1+2(\sqrt d+L_1+1)\). These do not depend on \(j,i,\kappa\).
* Hölder: \(\frac{p_c-p}{p_c}+\frac p{p_c}=1\), then the power \(\frac{p_c}2\). Correct.
* (3.5): \(h_Q^{N_0(p_c-p)/2}|\psi_Q|^{p_c}\le Ch_Q^{-n-1}\). Correct.
* (3.6): Minkowski for \(\frac p2\ge1\), \(\sum_Qh_Q^{-n-1}\le C\). Correct.
* Rescaling: both sides are multiplied by \(b^{i(d+2)}\). Correct.
* (3.2) \(\Rightarrow\) (3.1): \(j\mapsto\lfloor j/2\rfloor\), and the numbers \(i\) add up to \(j-1\). Correct.

**Corollary 3.2.** \(\varepsilon-\eta(p_c-p)=-\frac{\eta(p_c-p)}2\). Correct.

**Proposition 4.1.**
* Low part: only pairs with \(|c_\theta-c_{\theta'}|\le(2+2L)b^{-J}\); Hölder with \(p=2q\).
* (4.1): \(|\xi|^2-|\xi'|^2=\omega\cdot(\xi+\xi')\) exactly, and \(\frac{\xi+\xi'}2\) is within \((L+\sqrt d)b^{-j}\) of \(c_\tau\). The thickness gives \(2Ab^{-2J}\le2Ab^{-j}|\omega|\) for \(|\omega|\ge b^{-J}\). The constants add up to \(C_1\).
* Multiplier: in the variables \((\omega,\sigma')\) it is one fixed function, homogeneous of degree 0 and smooth away from 0. So Mikhlin's theorem gives a bound independent of \(\tau\) and \(j\).
* \(L^2\): \(m_\tau\ne0\) implies \(|c_\tau\cdot e-\frac\sigma{2|\omega|}|\le C_1b^{-j}\), which is exactly the slab in the definition of \(\mu\).
* Interpolation between \(L^2(\mathcal X)\) and \(L^{s_1}(\mathcal X)\) over the same measure space. Correct.
* Conclusion: \(\sum_\tau\rho_\tau\,\rho_\tau^{-q}\|\cdot\|_q^q\le\max(\dots)^q\) since \(\sum\rho_\tau\le1\).

**Theorem A.** Rescaling of (NC): \(|c_{\tilde\theta}\cdot e-\tilde\sigma|\le ub^{-i}\) is \(|c_\theta\cdot e-\sigma|\le ub^{-i-j}\), with the same \(u\) and the same range of \(u\). One step: \(u=(C_1+\sqrt d)b^{-j}\in[b^{-J},1]\). The algebra with \(\eta p=\frac12\gamma\alpha_qq\) and the induction \(B_J^p\le2C_*+b^{j_0dp/2}\) are correct.

**Theorem B.** (1) Correct. (2) \(\int_0^\infty\min(N,\lambda^{-s}G)\,d\lambda=\frac s{s-1}N^{1-1/s}G^{1/s}\). (3) \(Mg=\max(M_Qg,h_Q)\) on \(Q\), and \(m\ge\max(\langle g\rangle_Q,h_Q)^{1/s}\) on \(Q\). Exponent: \(\frac12(1-\frac1s)=\frac12-\frac1r\), \(a^s=\|f_\theta\|_p^r\). Correct.

**Sharpness.** The frequencies \(c_\theta\) are \(\rho\)-separated already in \(\mathbb R^d\), so \(\int_{B(0,\rho^{-2})}|\sum_\theta e^{i(x\cdot c_\theta+t|c_\theta|^2)}|^2\ge cN|B|\). Hölder gives the claim.

**Corollary D.** \(R^{-1}\le\rho^2\) puts the Fourier supports into caps of a \(J\)-family. In both changes of variables for tori the remaining phase is independent of \(k\).

**Corollary E.** (NC) for \(m\) costs the factor \(H^2\). \(\kappa(u)\le(1-|D|^{-k})\kappa(b^ku)\) for \(u\le u_0\): two points with the same first \(k\) digits have distance at most \(\sqrt d\,b^{-k}\le u_0\), so a whole word misses the slab. \(u_0\) exists by compactness, since \(\max_{y\in E}|y\cdot e-\sigma|\) is continuous and positive and tends to infinity with \(|\sigma|\).

**Where the hypotheses are used.** \(p<p_c\): only in Corollary 3.2. \(p>2\): only in Proposition 4.1 (\(\alpha_q>0\)). (NC): only for \(Q\in\mathcal D_{kj_0}\) and one relative width. Bourgain-Demeter: only in Lemma 2.1.

## 5. Second derivation of the critical step

The critical step is the inequality \(B_J^p\le C_*+\frac12B_{J-j_0}^p\). Here is a derivation that uses neither Proposition 3.1 nor the threshold \(\eta\). Put \(\vartheta=1-\frac p{p_c}\in(0,1)\).

**Step 1.** For \((G_\tau)_{\tau\in\mathcal D_j}\) and \(S\) as in II.3,
\[
\|G\|_p\le C_\varepsilon b^{j\varepsilon}\,\|S\|_p^{\vartheta}\Big(\sum_\tau\|G_\tau\|_p^2\Big)^{\frac{1-\vartheta}2}. \tag{R}
\]
(From (3.1) this is one application of Hölder: \(|G|^p=(|G|^{p_c}S^{-(p_c-p)})^{p/p_c}\,S^{p\vartheta}\).)

*Proof from refined decoupling at \(p_c\) with fattened tubes* (Demeter, arXiv:2002.09525v1, Theorem 1.4, for the extension operator; Kim, arXiv:2605.02246v1, first theorem of Section 3 with \(m=d\), \(E=1\) in the notation there, for functions with Fourier support in the \(R^{-1}\)-neighbourhood). Let \(R=b^{2j}\), let \(\delta_0>0\) be small, and fix an \(R\)-cube \(B\) with a cut-off \(\psi_B\).

* *Packets.* Let \(S_B^2=\sum_\tau|G_\tau\psi_B|^2*w_\tau\). Decompose \(G_\tau\psi_B=\sum_{T\parallel\tau}G_T\) and put \(h_T=((|G_\tau\psi_B|^2*w_\tau)(X_T))^{1/2}\), where \(X_T\) is the centre of \(T\). By 2.3(i),(ii), \(|G_T|\le Ch_T\) with rapid decay away from \(T\), and \(\sum_{T\parallel\tau}h_T^p|T|\le C\|G_\tau\psi_B\|_p^p\).
* *Groups.* Tubes with \(h_T\le R^{-K}\max h\) and tubes far from \(B\) are negligible. The others form \(O(j^2)\) groups with \(h_T\sim h\) and \(K_1\) active \(\tau\) with about \(\nu\) tubes each. Put \(V=K_1\nu|T|\). Let \(Y_M\) be the union of the \(b^j\)-cubes that meet about \(M\ge1\) of the tubes fattened by \(b^{j\delta_0}\). Put \(\beta=M|Y_M|/V\) and \(X=h^pM^{\frac p2-1}V\).
* *Upper bound.* Refined decoupling at \(p_c\) and Hölder on \(Y_M\) give \(\|G^{(\mathrm{group})}\|_{L^p(Y_M)}^p\le Cb^{j\varepsilon p}\beta^\vartheta X\).
* *Lower bounds.* On \(Y_M\) we have \(S_B^2\ge cb^{-Cj\delta_0}Mh^2\), so \(\int_{Y_M}S_B^p\ge cb^{-Cj\delta_0}\beta X\). Moreover \(M\le Cb^{Cj\delta_0}K_1\), so \((\sum_\tau\|G_\tau\psi_B\|_p^2)^{p/2}\ge cK_1^{\frac p2-1}h^pV\ge cb^{-Cj\delta_0}X\).
* *Conclusion.* \(\beta^\vartheta X=(\beta X)^\vartheta X^{1-\vartheta}\) gives (R) on \(B\), after summing \(O(j^3)\) terms. Sum over \(B\) with \(\sum_Bx_B^\vartheta y_B^{1-\vartheta}\le(\sum x_B)^\vartheta(\sum y_B)^{1-\vartheta}\), with \(\sum_B\int S_B^p\le C\int S^p\) (because \(\frac p2\ge1\)), and with Minkowski's inequality for the second factor. \(\square\)

**Step 2.** The \(L^2\) bound for the operator \(T\) of II.4 by \(TT^*\): \(T^*h=(P_\tau^*h)_\tau\), so \(TT^*\) is the multiplier operator with symbol \(\sum_\tau\rho_\tau|m_\tau|^2\). Hence \(\|T\|_{2\to2}^2=\sup\sum_\tau\rho_\tau|m_\tau|^2\le\mu\). With \(q=\frac p2\), (5.2) and \(\sum m=1\) this gives, as in the text,
\[
\|S\|_p^2=\|S^2\|_q\le C\big(1+b^{-j\gamma\alpha_q}\mathbb B\big),\qquad\sum_\tau\|F_\tau\|_p^2\le\mathbb B,\qquad\mathbb B=B_{J-j}^2 .
\]

**Step 3.** Insert this into (R) with \(G_\tau=F_\tau\):
\[
\|F\|_p^2\le C_\varepsilon b^{2j\varepsilon}\big(1+b^{-j\gamma\alpha_q}\mathbb B\big)^\vartheta\,\mathbb B^{1-\vartheta}\le C_\varepsilon b^{2j\varepsilon}\big(\mathbb B^{1-\vartheta}+b^{-j\gamma\alpha_q\vartheta}\,\mathbb B\big).
\]
Take \(\varepsilon=\frac14\gamma\alpha_q\vartheta\), then \(j=j_0\) so large that the second term is at most \(\frac12\mathbb B\), and use Young's inequality for the first term: \(B_J^2\le C(j_0)+\frac34B_{J-j_0}^2\). So \(B_J\) is bounded independently of \(J\). \(\square\)

**Consistency.** At \(p=p_c\) the argument fails exactly because \(\vartheta=0\); there logarithmic lower bounds are known. For \(\ell^2\) and arbitrary families it fails exactly because \(\mu\) can be 1. The bush example has (ratio to \(\ell^2\))\(^p\approx\max(N^{\frac p2-\frac{d+2}d},N^{1-\frac p2})\le1\) for \(2\le p\le p_c\) and gives no contradiction.

## 6. Attempts to break the statements; numerical evidence (not proof)

1. **\(n=2\), \(p=4\), exact.** The number of solutions of \(k_1+k_2=k_3+k_4\), \(k_1^2+k_2^2=k_3^2+k_4^2\) in \([1,N]\) is \(2N^2-N\) (counted for \(N=20,60,150\): 780, 7140, 44850). Hence \(\|\sum a_ke^{i(kx+k^2t)}\|_4^4=2(\sum|a_k|^2)^2-\sum|a_k|^4\) (normalised measure), and the ratio in Corollary D is at most \(2^{1/4}\) for all \(r\ge2\).
2. **\(n=4\) (\(p_c=\frac{10}3\)), \(a\equiv1\).** \(F=\sum_{k\in[N]^3}e(k\cdot x+|k|^2t)\), \(I_p(N)=\|F\|_p^p/N^{3p/2}\), \(N=8,16,\dots,1024\):

| \(p\) | \(I_p(8)\to I_p(1024)\) | ratio of the last two increments | predicted \(2^{-(5-3p/2)}\) |
|---|---|---|---|
| 2.5 | 1.435 → 1.477 | 0.416 | 0.420 |
| 3 | 2.429 → 3.120 | 0.707 | 0.707 |
| 3.1 | 2.76 → 4.03 | 0.785 | 0.785 |
| 3.2 | 3.17 → 5.58 | 0.871 | 0.871 |
| 3.3 | 3.66 → 8.42 | 0.966 | 0.966 |
| 10/3 | 3.852 → 9.869 | 1.000 | 1 |

(For \(p=2.5\) the increments are tiny and their ratios fluctuate between 0.35 and 0.53.) So \(I_p\) looks bounded for \(p<p_c\) (geometric increments) and linear in \(\log N\) at \(p_c\), as it should. Coefficients \(k_i^{-1/2}\) in one, two or three coordinates (mass near hyperplanes at all scales) gave smaller ratios to \(\|a\|_2\).

3. **Search for bad coefficients, \(n=4\), in the new range \(3\le p<\frac{10}3\).** Monotone ascent from several starting points for the largest value of \(\|F\|_p/(N^{3(\frac12-\frac1r)}\|a\|_r)\). Best values found for \(a_k=\alpha(k_1)\alpha(k_2)\alpha(k_3)\):

| \(p,\ r\) | \(N=8\) | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|
| 3, \(\infty\) | 1.344 | 1.383 | 1.410 | 1.429 | 1.441 |
| 3, 4 | 1.345 | 1.384 | 1.411 | 1.431 | |
| 3, 2 | 1.357 | 1.409 | 1.446 | 1.472 | 1.491 |
| 3.2, \(\infty\) | 1.434 | 1.500 | 1.554 | 1.598 | 1.634 |
| 3.2, 4 | 1.435 | 1.503 | 1.558 | 1.604 | |
| 3.2, 2 | 1.453 | 1.538 | 1.608 | 1.665 | 1.712 |

For general coefficients \(a_k\), \(k\in[N]^3\), \(N\le8\), the best values were at most 0.2 % larger. For \(r=\infty\) the best coefficients were always \(a\equiv1\) (up to symmetries). The increments decrease geometrically, also for \(r=2\). So I found no bad example; the search says nothing about large \(N\).

4. **NC for \((Mg)^{1/s}\)**, \(r=2.2,3,4,8\), \(d=1\) (\(J\le10\)) and \(d=2\) (\(J\le5\)), six types of data: constants between 1.07 and 2.22, independent of \(J\).
5. **Corollary E.** The NC constants of six Cantor sets of caps (\(d=2,3\)) are constant in \(J\) (1.25 to 2.00). For product Cantor sets with \(d=3\), \(p=3.2\), the ratio \(\|F\|_p/(\#\text{caps})^{1/2}\) saturates (at 1.39 to 1.46).
6. **(3.1)** for \(n=2\), \(b=2\), \(p=2,3,4,5,6\) (quotient of the two sides without \(C_\varepsilon b^{j\varepsilon}\)). A bush of \(2^j\) packets through the origin, \(j\le7\): the quotient saturates; for \(p=6\) it is 294, 335, 349 at \(j=5,6,7\), and its limit is 355.3. Lattices of packets, \(j\le5\): growth at most linear in \(j\). Random, sparse and strongly varying amplitudes, \(j\le5\): at most 21, no growth.
7. **Proposition 4.1** for exponential sums, \(n=2\), \(N=64,128\), \(j=1,\dots,6\), \(p=3,4,5,8\), five coefficient patterns (240 ratios): \(\|\sum_\tau|F_\tau|^2\|_q\) (without the averages \(w_\tau\)) divided by the right side with \(C=1\) is between 0.41 and 0.70.
8. **Identities** 2.2, 2.3(ii),(iii) and both changes of variables in Corollary D: confirmed exactly with a computer algebra system. (4.1) held at all sampled extreme points.
9. **The lemma in W7**, \(d=1\), random cascades, \(J=11\): no violation in 129960 cases.

## 7. Literature

Read at the cited places.

**Decoupling without loss below \(p_c\), and at \(p_c\).**
* Bourgain-Demeter, [arXiv:1403.5335v3](https://arxiv.org/abs/1403.5335v3) (26 July 2015), Theorem 1.1 and the remark "It is reasonable to hope ..." after it: known then only for \(n=2\), \(p\le4\).
* J. Du, [arXiv:2612.14426v1](https://arxiv.org/abs/2612.14426v1) (9 December 2026), Theorem 1.1: \(n=2\), \(\ell^2\), \(2\le p<6\). Also [arXiv:2612.33886v1](https://arxiv.org/abs/2612.33886v1) (21 December 2026): \((\log)^{1/6}\) at \(p=6\).
* X. Lai, S. Xu, [arXiv:2612.26385v1](https://arxiv.org/abs/2612.26385v1) (16 December 2026): \(n=3\), \(p=4\), \((\log)^{1/4}\).
* P. Cherevan, [arXiv:2510.20834v1](https://arxiv.org/abs/2510.20834v1) (14 October 2025), is no earlier result, although the title announces an "\(\varepsilon\)-free" estimate for the paraboloid: it concerns \(n=4\), \(p=6>p_c\), and its Theorem 8.1 (with a negative power of the frequency) cannot hold as printed, as one sees when one cap dominates.
* I. Oliveira, J. Ramos, [arXiv:2612.38022v1](https://arxiv.org/abs/2612.38022v1) (22 December 2026), Conjecture 1.1: lossless \(\ell^2\) decoupling for \(2\le p<p_c\) is stated as a conjecture.

**Tori (exponential sums, \(\ell^2\), no loss).**
* Deng-Fan-Guo-Guo-Luo, [arXiv:2609.18670v2](https://arxiv.org/abs/2609.18670v2) (28 October 2026; first version 16 September 2026): \(\mathbb T^1\), \(2<p<6\).
* K. Yang, [arXiv:2612.31158v1](https://arxiv.org/abs/2612.31158v1) (18 December 2026): \(\mathbb T^2\), \(p<4\); \(\mathbb T^d\), \(p\le2+\frac2d+\varepsilon_d\) ("part of the conjectured range" for \(d\ge3\)).
* Z. Wang, [Hexagon 2612.09439v2](https://hexagonmath.org/abs/2612.09439) (27 December 2026): flat tori, \(p<2+\frac2d\).
* L. Wei, [arXiv:2612.43362v1](https://arxiv.org/abs/2612.43362v1) (27 December 2026): the critical exponent with the sharp power of the logarithm, deduced from one lossless subcritical exponent; no new subcritical exponents.
* So on \(\mathbb T^d\) Corollary D is new only for \(d\ge3\) and \(p>2+\frac2d+\varepsilon_d\); relative to Part I it is new only for \(d\ge3\) and \(p\ge2+\frac2{d-1}\).

**\(\ell^q(L^p)\) decoupling with \(\varepsilon\)-loss.** T. Yang, [arXiv:2404.17748v3](https://arxiv.org/abs/2404.17748v3) (3 May 2024), Theorems 4 and 8; Guo-Oh-Zhang-Zorin-Kranich, [arXiv:2011.09451v2](https://arxiv.org/abs/2011.09451v2) (5 February 2022).

**Epsilon removal above the critical exponent.** Bourgain-Demeter-Guth, [arXiv:1512.01565v3](https://arxiv.org/abs/1512.01565v3) (1 April 2016), Section 5; Killip-Visan, [arXiv:1409.3603v1](https://arxiv.org/abs/1409.3603v1) (11 September 2014), Theorem 1.1.

**Refined and weighted decoupling.**
* [GIOW] [arXiv:1808.09346v1](https://arxiv.org/abs/1808.09346v1) (28 August 2018), Theorem 4.2; Demeter, [arXiv:2002.09525v1](https://arxiv.org/abs/2002.09525v1) (21 February 2020), Theorem 1.4; Singh-Singh, [arXiv:2608.28711v1](https://arxiv.org/abs/2608.28711v1) (28 August 2026), Theorems 1.1, 1.2, Proposition 2.1.
* Carbery-Iliopoulou-Wang, [arXiv:2302.11877v3](https://arxiv.org/abs/2302.11877v3) (19 August 2024), Theorem 4.1; Carbery-Li-Pang-Yung, [arXiv:2510.04345v2](https://arxiv.org/abs/2510.04345v2) (13 December 2026), Theorems 2.1, 2.2.
* Du-Ou-Ren-Zhang, [arXiv:2309.04501v1](https://arxiv.org/abs/2309.04501v1) (8 September 2023); Kim, [arXiv:2605.02246v1](https://arxiv.org/abs/2605.02246v1) (4 May 2026); Gan-Wu, [arXiv:2403.05017v1](https://arxiv.org/abs/2403.05017v1) (8 March 2024). They treat weights or subsets with \(\varepsilon\)-loss; no overlap with Theorems A and B.

**High-low.** Guth-Maldague-Wang, [arXiv:2009.07953v1](https://arxiv.org/abs/2009.07953v1) (16 September 2020); Li-Yung, [arXiv:2609.33949v1](https://arxiv.org/abs/2609.33949v1) (27 September 2026); Guth-Maldague-Oh, [arXiv:2403.18431v2](https://arxiv.org/abs/2403.18431v2) (22 January 2025) and [arXiv:2307.06445v2](https://arxiv.org/abs/2307.06445v2) (27 March 2024). I found no version of II.4 for \(n\ge3\) there.

**Non-concentration.** Das-Fishman-Simmons-Urbański, [arXiv:1504.04778v5](https://arxiv.org/abs/1504.04778v5) (15 February 2017), Definition 1.1; Khalil, [arXiv:2305.00527v3](https://arxiv.org/abs/2305.00527v3) (28 December 2024), Section 1.2; Baker-Khalil-Sahlsten, [arXiv:2407.16699v3](https://arxiv.org/abs/2407.16699v3) (20 December 2024), Definition 1.1. Peng-Tang-Zheng, [Hexagon 2612.08518v2](https://hexagonmath.org/abs/2612.08518) (26 December 2026), use it for lifts to paraboloids, for a different question and with \(\varepsilon\)-loss.

**Fractal sets of caps, with \(\varepsilon\)-loss.** Chang-de Dios Pont-Greenfeld-Jamneshan-Li-Madrid, [arXiv:2012.11458v2](https://arxiv.org/abs/2012.11458v2) (8 December 2021), Theorem 1.1; Demeter-Fu, [arXiv:2605.24109v1](https://arxiv.org/abs/2605.24109v1) (22 May 2026), first theorem of the introduction.

**Search.** arXiv API (four batches of title and abstract queries), the arXiv listings of math.CA, AP, NT, CO, FA up to Wednesday 30 December 2026, and Hexagon (search page and feeds, 30 December 2026). **Result: no source with \(\ell^r\) decoupling without loss, \(r>2\), for \(n\ge4\) and \(\frac{2(n-1)}{n-2}\le p<p_c\).** This is not a proof of novelty.

## 8. Limits of this audit

* Part I, `NOTE-DIMENSION-3.md` and the paper [P] were not audited. Every statement above that refers to Theorem 1 is relative to them.
* OpenAlex and zbMATH did not answer; MathSciNet and Google Scholar were not available. The papers of Kleinbock-Lindenstrauss-Weiss, Coifman-Rochberg and Guth-Solomon-Wang were not read.
* The theorem of Bourgain and Demeter was taken as given. For the comparison in Section 5 the same holds for refined decoupling with fattened tubes.

The programs of Section 6 and their outputs are in `checks-all-dimensions/audit-c`.
