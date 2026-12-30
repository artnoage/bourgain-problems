*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. Part A: Sections 0 to 5. It read the first version of `INDEPENDENT-PROOF.md` (sha256 ae7fe27520b5fc598d9d209b3f7ba416e38b9693cecaa6d25a696c15d2c279e3); its findings are carried out in the public version. The original of this report has the sha256 1fe48fd0a456eb3d13314549631792f2a783c4696e7425f05bf7567c52b739f3; internal file names were removed.*

# Audit A: Sections 0 to 5 of the second proof

30 December 2026, second version of this report. It differs from the first version only in Section 6, where one number is withdrawn and a supplementary test is added, and in the last item of Section 8. All verdicts and findings are unchanged. Object: version 1 of the text, 99549 bytes, sha256 `ae7fe27520b5fc598d9d209b3f7ba416e38b9693cecaa6d25a696c15d2c279e3` (checked).

## 1. Verdict

**Sections 0 to 5 as a whole: VALID WITH MINOR FIXES.**

I re-derived every statement of these sections line by line. I found no gap and no false statement. The fixes in Section 2 only add wording: conventions, a factor \(2\pi\), a trivial case. None of them changes a step of a proof or what a constant depends on.

- Lemma 4.1, the main point, is correct. It also holds for \(K=5\) with exactly four anchors and four co-anchors, and it is uniform in \(h\). Section 5 below gives a second, shorter proof that uses only the types cot1 and tan1.
- Proposition 5.3 and Corollary 5.4 are correct as stated.
- Every number \(B\) in Sections 3 to 5 depends on \(\Lambda\) only (Section 4 below).

Theorem 1 also needs Sections 6 to 9. I read them only to see how my part is used, and I give no verdict on them.

| Place | Verdict | Finding |
|---|---|---|
| Lemma 0.1 | VALID | |
| Lemma 0.2 | VALID | |
| (0.1) to (0.5) | VALID | |
| 1.1 (a), (b), (c), (d) | VALID | |
| 1.2 (e) | VALID | |
| (1.2), (1.3) | VALID | |
| Lemma 1.1 | VALID | |
| Lemma 1.2 | VALID | |
| Lemma 1.3 | VALID | |
| Lemma 2.1 with the definition of a gadget | VALID WITH MINOR FIXES | F1, F2 |
| Remark 2.2 | VALID | |
| Lemma 2.3 | VALID | |
| (3.1) to (3.3) | VALID | |
| Lemma 3.1 | VALID WITH MINOR FIXES | F3, F4 |
| Lemma 3.2 | VALID | |
| (3.5) | VALID | |
| Lemma 3.3 | VALID | |
| Lemma 4.1 | VALID | |
| 5.1: definitions, (5.2), (5.3) | VALID WITH MINOR FIXES | F5 |
| Lemma 5.1 | VALID WITH MINOR FIXES | F6 |
| Lemma 5.2 | VALID | |
| Proposition 5.3 | VALID WITH MINOR FIXES | F7 |
| Corollary 5.4 | VALID | |

## 2. Findings

All findings are cosmetic. The statements remain true with the same dependence of the constants.

**F1. Section 2.1, definition of a gadget.** The words "gadget of precision ε" should include the bound for \(|\mathrm{Exc}_K|\). Step 5.3 (B) uses this bound for every block. That includes block 0 of a later epoch, whose precision \(\gamma'\) is larger than the \(\varepsilon=\delta^4\) of its construction. Both conditions become weaker when ε grows, so all gadgets in the text satisfy the full definition. Corrected text:

```text
We call φ: T^m → (−1,1) a gadget of precision ε for the primes ≤ 𝒦 if φ = tanh G with a real
trigonometric polynomial G, G(y+e_1/2) = −G(y), and if (2.1) and |Exc_K(m)| ≤ εK^m hold for all
primes 5 ≤ K ≤ 𝒦. (Both conditions become weaker if ε is increased or 𝒦 is decreased.)
```

**F2. Proof of Lemma 2.1, union bound.** The elements of the net must themselves satisfy sup|F| ≤ 1 and Lip F ≤ 1, because the estimates for the expectation and the concentration are applied to them. Corrected text:

```text
(round the values at the points of a grid of mesh ε/64, and choose one function of the set in
every non-empty class of functions with the same rounded values)
```

**F3. Proof of Lemma 3.1, two places.** In (i), \(\kappa_\sigma\) is unbounded at the ends of the open arcs, so it is only locally absolutely continuous there. The estimate is not affected. In (ii), in the line before (3.4), part (i) is applied to the measures \(d\omega_j\prod_{l\ne j}\rho_l(\omega_l)d\omega_l\). They are not probability measures, since the variable \(\omega_j\) has mass \(2\pi\). The proof of (i) gives the same bound with an extra factor \(2\pi\). Corrected text:

```text
(i): ... κ_σ is a monotone and locally absolutely continuous function of ω_j ...
(ii): ... (i) with q = Λ, applied for every j to the measure dω_j∏_{l≠j}ρ_l dω_l (density ≤ Λ in
every variable; its mass 2π only changes the constant), gives
```

**F4. Section 3.2 and Lemma 3.1 (ii), "Lipschitz constant B on S_σ".** \(S_\sigma\) is not convex, so bounds for derivatives do not give two-point estimates by themselves. The two-point estimates are true. Corrected text, to be added in 3.2:

```text
(These are two-point estimates on S_σ, which is not convex: if |cot ω|, |cot ω'| ≤ 2Ξ, then
|cot ω−cot ω'| = |sin(ω−ω')|/|sin ω sin ω'| ≤ (1+4Ξ²)|ω−ω'|, and if |C|, |C'| ≥ 1, then
|C/|C|−C'/|C'|| ≤ 2|C−C'|. The function W_σ is Lipschitz on the whole torus and vanishes outside
S_σ; so if Y is bounded and Lipschitz on S_σ, then YW_σ, extended by 0, is Lipschitz.)
```

**F5. Section 5.1, definition of 𝓔[Ω] and 𝒩(η).** \(E_\sigma(\cdot;\ell)\) is not defined if some \(\cot\omega_j\) (respectively \(\tan\omega_j\)) is infinite or if \(C_q=0\). On such lines \(w_\sigma=0\), so a convention is enough. Corrected text:

```text
If w_σ(ℓ) = 0, the numbers E_σ(x;ℓ) may be undefined. We consider only Ω with Ω(r,σ,ℓ) = 0 whenever
w_σ(ℓ) = 0, and products with the factor Ω(r,σ,ℓ) = 0 or w_σ(ℓ) = 0 are 0 by definition.
```

**F6. Lemma 5.1, proof of (S2).** The weight \(\tilde w\) is formed with \(2h\), which may exceed 1, and with other cutoffs. So Lemma 3.1 (i) and (S1) do not apply literally. Their proofs do. Corrected text:

```text
(Lemma 3.1 (i) holds on the set {|ξ_j| ≤ 4Ξ, |C_q| ≥ 1/2} with the same proof, and 2h ≤ 2. So the
first part of (S1) holds for w~.)
```

**F7. Proposition 5.3, parts (B) and (C).** Two trivial points are missing. The bound \(|b_i|\le Bm\) uses that the mean of |η| over the points of 𝒪 with a given t-coordinate is at most \(K m\). In (C), Lemma 4.1 is applied to \(b_j/(Bm)\), which needs \(m\neq0\). Corrected text:

```text
(B): ... |b_i| ≤ Bm, because the mean of |η| over the points of 𝒪 with a given t-coordinate is ≤ Km.
(C): If m = 0, then η = 0 on 𝒪, and we take b = 0 and λ_𝒪 = 0. Let m > 0.
```

**F8. Section 5.1, hypotheses (a remark, not an error).** (D3) is not used in Section 5, and (D4) enters only through (3.5). It would help the reader to say that (D3) is used only in 6.2, where it makes the slow term \(ib_0\) available against the single obstruction \(\sin2\Psi\).

**Remark R1 (no correction needed).** The types \((q,\varsigma)\) are not needed for Lemma 4.1 (see Section 5 below). As far as I can see, they are not needed elsewhere either. Sections 5 to 9 use \(T_K\) only through Lemma 1.2, Section 3, Lemma 4.1, the normalisation \(p_r=1/(R|T_{K_r}|)\) and the evenness of the profile in 7.1. A mistake in the algebra of the types \((q,\varsigma)\) would therefore not endanger the theorem. I found none.

## 3. Special questions

### Section 0

- **Lemma 0.2.** \(\hat F(n)=0\) if and only if \(\hat F(-n)=0\), and \(S_j(n)\) is a quotient of two convergent sequences with a limit of the denominator that is not 0. So it is eventually constant, and the limit pattern is symmetric.
- **(0.1).** The choice \(t=4s/(\pi^2\sigma^2)\) in \(\exp(-ts+\pi^2t^2\sigma^2/8)\) gives \(\exp(-2s^2/(\pi^2\sigma^2))\), as stated. (0.2) to (0.5) were recomputed and are correct.
- **The density k.** \(k(0)=0.399\), and the maximum is 0.767, at \(\operatorname{artanh}\tau=1.915\). So \(k\le1\), and \(k\ge1/3\) for \(|\tau|\le3/4\).

### (a) Sections 1.1 to 1.3

- **The correction Q.** A frequency \((n,\nu')\) is slow for \(H(N,M+m)\) if and only if \(n\) is slow for \(H(N,M)\) and \(\nu'\in N\mathbf Z^m\). On slow frequencies the pattern of \(\tilde F=Fe^{ia\varphi}\) is \(-(-1)^{\nu'_1}\). This is the required sign −1 for even \(\nu'_1\), but +1 for odd \(\nu'_1\). The function Q in (1.1) is half the difference of \(\langle\tilde F\rangle\) and its translate by \(e_1/2\), so it is exactly the slow part of \(\tilde F\) with the sign +1. After its removal the pattern can be set to −1 there, on a symmetric set. So \(\tilde F-Q\) has the sign −1 on all slow frequencies.
- **Waves with a non-symmetric α.** The pattern is \(S(n,k)=\alpha(c_n)\), \(S(n,-k)=\alpha(-c_n)\). The negative of \((n,k)\) is \((-n,-k)\), and \(S(-n,-k)=\alpha(-c_{-n})=\alpha(c_n)\). So S is symmetric although α is not. For slow n we have \(c_n=0\), so \(S=\alpha(0)=-1\).
- **(1.2), (1.3), Lemma 1.1** were recomputed and are correct. In (1.3) the frequencies \(k_\iota\pm k_{\iota'}\) receive two products each and \(2k_\iota\) receives one, as listed.

### (b) Lemma 1.2

- The key identity \(P_\alpha(\xi h)=\kappa h\) holds. For \((q,\varsigma)\) the coefficients of \(\xi h\) at the characters 1 and \(1+q\) are \(2^{-1/2}(C_0-\varsigma|C_q|)\) and \(-2^{-1/2}\varsigma e^{i\gamma}(C_0-\varsigma|C_q|)\). They are κ times those of h.
- This gives \(\mathrm{res}_j=2i\kappa u_jh_j\) for cot1 and \((q,\varsigma)\), and \(\mathrm{res}_j=-2i\kappa u_j\) for tan1. So (1) holds, also at an index with \(h_j=0\).
- For \(K=5\), \(q\in\{1,2\}\) and \(1+q\in\{2,3\}\). In general \(2\le1+q\le(K+1)/2<K\), so \(0,1,1+q\) are different characters.
- (4): the numbers \(2\pi qj/K+\gamma\) are \(2\pi/K\)-separated, so at most one index is exceptional.
- (5): under a shift by l, \(C_q\) is multiplied by \(e(ql/K)\) and \(h_j\) becomes \(e(-l/K)h_{j+l}\).

### (c) Lemma 1.3

- The formulas solve (1.5). The number c is consistent: \(\sum_{l\ne0}\overline{h_l}D_l=\mathcal R/(2i)+c(K-1-i\sigma')\) and \(D_0+\mathcal R/(2i)=c(1+i\sigma')\), which add up to \(Kc\).
- Uniqueness is proved correctly. It is needed, because different points of a line may satisfy (1.4) and must give the same D.
- G is closed, D is continuous on G, and the closed set where R vanishes on the whole line covers the rest.
- The Lipschitz bound holds on each of the finitely many closed sets, by two-point estimates with denominators \(\ge c_1\). The gluing along segments is correct.

### (d) Lemmas 2.1 and 2.3

- **Correlations.** In (C2) the second family is \((j_1(1-j/j_2)v+(j/j_2)s)/K\). Its v-coefficient is not 0 for \(j\ne j_2\). If a point of the first family and a point of the second one have the same v-coefficient, they differ by \(-(j'/j_2)s/K\) with \(j'\ne0\). This is what \(\mathrm{Exc}_K\) controls.
- **Exceptional set.** Markov's inequality gives \(|\mathrm{Exc}_K|\le K2^{m/8-(m-1)/2}K^m\).
- **Gaussian comparison.** \(\|\Sigma^{1/2}-1\|_{HS}\le\|\Sigma-1\|_{HS}\), because \(|\sqrt\lambda-1|\le|\lambda-1|\) for \(\lambda\ge0\).
- **Concentration.** Φ has the Lipschitz constant \(n2^{-m/16}\). (0.1) gives the exponent \(\varepsilon^22^{m/8}/(8\pi^2n^2)\), and \(8\pi^2<80\).
- **Is \(m\ge C_2\mathcal K\log(\mathcal K/\varepsilon)\) enough? Yes.** The largest net is that of the Lipschitz functions of \(n\le2\mathcal K\) variables. Its logarithm is at most \((C/\varepsilon)^{4\mathcal K}\). It must be smaller than \(\varepsilon^22^{m/8}/(320\mathcal K^2)\), which means \(m\ge C\mathcal K\log(C/\varepsilon)+C\log\mathcal K\). The net for y (logarithm \(Cm^2+Cm\log(1/\varepsilon)\)) and the at most \(\mathcal K^{m+4}\) configurations are much smaller.
- **Lemma 2.3.** Block l is averaged against \(F^{[l]}\), which is F smoothed by all later blocks. Conditioning on all of them except the strongest one gives \(|F^{[l]}|\le Q_1a_{*,l}^{-2}\). One derivative costs another factor \(a_{*,l}^{-1}\). The errors of the blocks are added and never multiplied. The composition with P in the step \(l=0\) costs one factor Λ. In (2) the averaging stops before the last exceptional block, so only non-exceptional blocks are used.

### (e) Section 3

- **Lemma 3.1 (i).** \(|I|\le3\) and \(K\ge5\) leave at least two free sites, and by Lemma 1.2 (4) one of them has \(E_j\ge2/K^2\). For \(K=5\), \(|I|=3\) this is just enough. κ is monotone and locally absolutely continuous in \(\omega_j\) on both arcs, also where \(C_q\) passes through 0.
- **Lemma 3.1 (ii).** The functions \(f_j\) are Lipschitz and vanish outside \(S_\sigma\), so there are no boundary terms. The denominator of \(c_j\) is at least \(4K^{-6}\) on \(S_\sigma\). The density D(z) of κ is bounded and Lipschitz with constants B, which gives \(|E_I[Yw^h]-D(0)|\le Bh\) and the limit. Only \(\rho_j\le\Lambda\) and \(\mathrm{Lip}\rho_j\le\Lambda^2\) are used, not the anchors.
- **Lemma 3.1 (iii).** \(|I|\le2\) is needed because the changed site becomes a fixed one, and it is assumed.
- **Lemma 3.2, (3.5), Lemma 3.3** are correct. At least three anchors are different from site 0, and \(2\pi<7\).

### (f) Lemma 4.1

- **Admissibility.** In every test measure one coordinate \(x=\cot\omega_c\) (or tan) is determined by \(\kappa=z\), with z uniform in \([-h/2,h/2]\). Its conditional density is at most \(Bh^{-1}T(\kappa/h)\) with respect to \(\rho_c\). So all measures are compared with \(w^h\) itself, and the constants do not depend on h.
- **Step 1.** The change \(y'=y+\cot\omega-\cot\omega'\) leaves x and κ unchanged. The variable z is independent of all other data, so the changed configuration is admissible as well.
- **Step 2.** The elementary fact on almost additive functions is correct, with the constant \(4\varepsilon_2/L\).
- **Step 3.** The common λ needs a site different from \(a_1,\dots,a_4\). For \(K=5\) there is exactly one.
- **Step 4** is correct.
- **Step 5.** \(K\kappa_\sigma=\sum_{i\ne a}c_i\xi_i-\theta'\) with \(0\le\theta'\le1\) is right. κ is strictly increasing in x on \(J_c\) and takes the value z exactly once. The two anchors \(a_1,a_2\) give \(|\sin(\gamma_1-\gamma_2)|\ge2/K-1/(50K^2)\ge1/K\), and \(|\mathcal B_q||\sin(\gamma_1-\gamma_2)|\le\sum_i|\mathrm{Re}(e^{i\gamma_i}\mathcal B_q)|\).
- **Step 6.** At least three co-anchors are different from j. The sites \(i\ne j\) satisfy \(|\xi_i|\le X_1\), so (4.5) applies to them.
- **Order of the numbers in 4.1.** All inequalities used in Lemmas 3.2 and 4.1 hold. I checked them exactly for Λ = 10, …, 399, 1000, 5003, 10007 and all primes \(5\le K\le\Lambda\), and by hand in general.

### (g) Section 5

- **(S1) to (S3).** For (S1), \(\sup|F|\le1/h\) and \(\mathrm{Lip}F\le Bh^{-2}\), and Lemma 3.1 (i) gives (2.4) with \(Q_1\le B\). So the error is at most \(B\varpi\).
- **Reduction (A).** The minimality of λ* replaces ϖ by h in the final inequality. This works because \(\mathcal N(\sin2\Psi)\le Bh\).
- **Smoothing (B).** \(\mathcal P^2\) is a mean over (C2). Given \(\omega_{j_1}\), the two lines have different free phases with \(|I|=2\) on each, which gives (2.4) with \(a^{-2}\) and \(Q_1\le B\). The points \(\omega_0=\Psi(x)\) and \(\omega'_{j_2}=\Psi(x'')\) do not depend on the averaging variable. The bounds for exceptional s depend only on s, so one can average over s for fixed x''. Their total contribution is at most \(B\varepsilon_bh^{-2}+B\sum_{l<b}\varepsilon_la_{*,l}^{-2}+B\varpi\le B\varpi\).
- **Model (C).** The pairs (s,v) parametrise all r-lines of 𝒪, because every line meets the slice \(t=t_0\) in exactly one point. So Lemma 4.1 applies.
- **Several primes (D).** Every \(x_r\) is uniform on O, and given \(x_{r-1}\) it is uniform on its \(H_r\)-orbit. The probabilities are \(\frac12\cdot\frac{19}{20}-\frac1{20}=\frac{17}{40}\ge\frac25\). The chain has \(R\le\Lambda\) steps and the errors add up.
- **Duality.** Corollary 5.4 is a correct separation argument in \(\mathbf R^O\). The set 𝒦 is convex, compact and symmetric, and the maximum of the linear functional over it is \(2B_5\theta_0\mathcal N(\eta)+2B_5\beta_0\|\eta\|\).
- **Positivity.** The corollary gives \(|\Omega|\le2B_5\theta_0w\), so \(w+\Omega\ge0\) as soon as \(2B_5\theta_0\le1\). This is how 6.3 uses it.
- **Role of (D3).** None in Section 5 (see F8).

## 4. Dependence of the constants

The order of choice is \(C_2\), then the explicit polynomials of 4.1, then the numbers B of Section 3, then \(B_5\), then \(B_*\) and \(\delta_*\). Section 3.2 uses Ξ before its definition. This is not circular, because Ξ is an explicit polynomial in Λ. I looked for a hidden dependence in these places:

| Quantity | Where it could enter | Why it does not enter B |
|---|---|---|
| number of blocks b | Lemma 2.3; exceptional s in 5.3 (B) | errors are added; the sum over the blocks is part of ϖ |
| dimensions \(m_l\) | gadgets | they enter only through \(\varepsilon_l\); the Lipschitz constants \(4^{m_l}\) are never used in Sections 3 to 5 |
| N | 5.1, 5.3 (D) | only \(R\le\Lambda\) and \(K_r\le\Lambda\) are used |
| h | Lemma 3.1, Lemma 4.1, (S1), 5.3 (B) | densities are compared with \(w^h\); negative powers of h occur only with the factor \(\varepsilon_b\), inside ϖ |
| \(L_P\) | (3.5) | it stands there explicitly |
| orbit O, η, δ, extra variables ϑ | Section 5 | they do not occur in any constant |

Where the text makes K, R or b successive steps (Lemma 3.1 (iii), 5.3 (D), Lemma 2.3), the errors are added. No argument multiplies B by B a number of times that depends on Λ. So B stays polynomial.

**The other general questions.**

- *Is a constant used before it is chosen?* Only Ξ, as explained above.
- *Is a sentence stronger than what is proved?* No theorem or lemma is. Two informal sentences are looser than the results: "this is the only linear relation" (end of 1.4) means Proposition 5.3, and "polynomial in K" (plan of the proof) means polynomial in Λ.
- *Is a genericity or smallness assumption used without being stated?* No. The conditions \(\varpi\le1\), \(\varpi\le1/B_5\) and \(\sum a_l\le1/(2\Lambda)\) are stated where they are used. F5 and F7 concern degenerate cases only.
- *Are quoted theorems used with their hypotheses?* Sections 0 to 5 use only textbook facts without proof: the inequalities of Jensen and Markov, the duality of \(L^1\) and \(L^\infty\) (Lemma 3.1), and the separation of a point from a compact convex set in \(\mathbf R^n\) (Corollary 5.4). Their hypotheses are satisfied.

## 5. Second derivation of the most critical step (Lemma 4.1)

**Statement.** Let \((\rho_j)\) be a regular family, \(0<h\le1\), \(|b_j|\le1\) measurable, and suppose (4.1) *for σ = cot1 and σ = tan1 only*. Then there is λ with \(|\lambda|\le B\) and \(E|b_j(\omega_j)-\lambda\sin2\omega_j|\le B\bar\varepsilon\) for every j.

This is slightly more than Lemma 4.1: the types \((q,\varsigma)\) and the term h are not needed, and three anchors and three co-anchors are enough. I use the numbers of 4.1, \(\beta_j=b_j/\sin^2\omega_j\), and \(\beta_a[y]=\beta_a(\omega_a[y])\) for an anchor a.

**(1) Exchange relation.** Let c be an anchor, \(j_1\ne j_2\) two other sites, and let \((\omega_{j_1},\omega_{j_2})\), \((\omega'_{j_1},\omega'_{j_2})\) be random pairs on one probability space with

- \(\cot\omega_{j_1}+\cot\omega_{j_2}=\cot\omega'_{j_1}+\cot\omega'_{j_2}=:S\),
- laws at most \(B\,\rho_{j_1}\otimes\rho_{j_2}\),
- all four cotangents at most \(3X\) in absolute value, and \(L+s_0+K\le|S|\le3X-s_0-K\).

Then

\[E|\beta_{j_1}(\omega_{j_1})+\beta_{j_2}(\omega_{j_2})-\beta_{j_1}(\omega'_{j_1})-\beta_{j_2}(\omega'_{j_2})|\le B\bar\varepsilon.\tag{A1}\]

Proof. Let the other sites \(i\ne c\) be typical, let z be uniform in \([-h/2,h/2]\), all independent of the two pairs, and put \(\cot\omega_c=x=Kz-S-\sum_{\text{typical}}\xi_i\). So \(L\le|x|\le3X\), \(W_{cot1}=1\) and \(\kappa_{cot1}=z\) for both configurations, with the same x. Both laws are cot1-admissible, as in Step 1 of the text. Subtract the two relations \(E|\sum_i\beta_i(\omega_i)|\le B\bar\varepsilon\). ∎

**(2) An anchor is affine.** Let \(a',a,c\) be different anchors, \(f(s)=\beta_{a'}[s]\) on \(I=[L,4L]\). Apply (A1) with \(j_1=a'\), \(j_2=a\) to the pairs with the cotangents \((s,y)\) and \((s',y+s-s')\), where \(s,s'\in I\) and \(y\in[X,2X]\) are uniform and independent. Take the mean over y inside the absolute value. With \(\ell(u)=X^{-1}\int_X^{2X}(\beta_a[y+u]-\beta_a[y])dy\) and \(\Phi(s,s')=|f(s)-f(s')-\ell(s-s')|\) this gives \(\iint_{I^2}\Phi\le\varepsilon_1:=B\bar\varepsilon\).

For \(s,s'\in[L,3L]\) and \(u\in[L/2,L]\),

\[|[f(s+u)-f(s)]-[f(s'+u)-f(s')]|\le\Phi(s+u,s)+\Phi(s'+u,s').\]

The integral of the right side over all \(u,s,s'\) is at most \(4L\varepsilon_1\). So there is \(\eta\in[L/2,L]\) such that \(g(s)=f(s+\eta)-f(s)\) satisfies \(\iint_{[L,3L]^2}|g(s)-g(s')|\,ds\,ds'\le8\varepsilon_1\). Let \(\lambda\eta\) be the mean of g over \([L,3L]\). Then \(\int_L^{3L}|g-\lambda\eta|\le4\varepsilon_1/L\), and \(|\lambda|\le B\).

Let \(f_\eta(s)=\eta^{-1}\int_0^\eta f(s+v)dv\) for \(s\in[L,3L]\). Two facts:

- \(f_\eta'=g/\eta\) almost everywhere, so \(|f_\eta(s)-f_\eta(L)-\lambda(s-L)|\le8\varepsilon_1/L^2\).
- \(f_\eta(s)-f(s)=\eta^{-1}\int_0^\eta\ell(v)dv+r(s)\) with \(\int_L^{3L}|r|\le\eta^{-1}\iint_{I^2}\Phi\le2\varepsilon_1/L\).

Hence there is a constant \(c'\) with

\[\int_L^{3L}|\beta_{a'}[s]-\lambda s-c'|\,ds\le18\varepsilon_1/L.\tag{A2}\]

**(3) Transfer to all sites.** Let \(j\ne a'\) and let c be an anchor different from j and a'. Apply (A1) with \(j_1=j\), \(j_2=a'\): \(\omega,\omega'\) are independent with the law \(\rho_j\) conditioned to \(|\xi|\le X_1=L/4\), y is uniform in \([\frac32L,\frac52L]\), and \(y'=y+\cot\omega-\cot\omega'\in[L,3L]\). Here \(|S|\ge\frac54L\ge L+s_0+K\), because \(L/4=X_1\ge s_0+K\). By (A2) we may replace \(\beta_{a'}[y]\), \(\beta_{a'}[y']\) by \(\lambda y+c'\), \(\lambda y'+c'\). So

\[E|\beta_j(\omega)-\beta_j(\omega')-\lambda(\cot\omega-\cot\omega')|\le B\bar\varepsilon.\]

The mean over ω' inside the absolute value gives a number \(\beta^\circ_j\) with \(E[1\{|\xi_j|\le X_1\}|\beta_j(\omega_j)-\lambda\xi_j-\beta_j^\circ|]\le B\bar\varepsilon\) for all \(j\ne a'\), with \(\lambda=\lambda(a')\). A second anchor a'' gives the same with \(\lambda(a'')\) for all \(j\ne a''\). For a site different from a' and a'' both hold, and \(E|\cot\omega-\cot\omega'|\ge E|\sin(\omega-\omega')|\ge1/B\). So \(|\lambda(a')-\lambda(a'')|\le B\bar\varepsilon\), and one λ serves all sites. Multiplication by \(\sin^2\omega_j\le1\) gives, for all j,

\[E\big[1\{|\xi_j|\le X_1\}\,|b_j(\omega_j)-\tfrac\lambda2\sin2\omega_j-\beta^\circ_j\sin^2\omega_j|\big]\le B\bar\varepsilon.\tag{A3}\]

**(4) The same with tan.** The substitution \(\omega_j\to\pi/2-\omega_j\) exchanges cot1 and tan1 (energies, κ, weights), anchors and co-anchors, sin² and cos², and it fixes \(\sin2\omega_j\). So there are \(\lambda',\beta'_j\) with

\[E\big[1\{|\zeta_j|\le X_1\}\,|b_j(\omega_j)-\tfrac{\lambda'}2\sin2\omega_j-\beta'_j\cos^2\omega_j|\big]\le B\bar\varepsilon.\tag{A4}\]

**(5) Comparison.** On \(D=\{1/X_1\le|\xi_j|\le X_1\}\) both hold, and \(P(D)\ge1-8\Lambda/X_1\ge\frac34\). The difference of the two approximations is

\[p(\omega)=\tfrac12(\beta^\circ_j-\beta'_j)+\tfrac12(\lambda-\lambda')\sin2\omega-\tfrac12(\beta^\circ_j+\beta'_j)\cos2\omega=A_0+A_1\cos(2\omega-\omega_0),\quad A_1\ge0,\]

and \(E[1_D|p(\omega_j)|]\le B\bar\varepsilon\). Let \(M=\max(|A_0|,A_1)\). For \(0<s\le\frac14\) the set \(\{|p|\le sM\}\) has measure at most \(C\sqrt s\): it is empty if \(A_1\le M/2\), and otherwise \(\cos(2\omega-\omega_0)\) lies in an interval of length \(4s\). Since \(\rho_j\le\Lambda\), the choice \(s=1/(C\Lambda^2)\) gives \(P(|p(\omega_j)|\le sM)\le\frac14\). Hence \(\frac12sM\le B\bar\varepsilon\), that is \(M\le B\bar\varepsilon\). So \(\lambda-\lambda'\), \(\beta^\circ_j\) and \(\beta'_j\) are all \(O(B\bar\varepsilon)\).

The sets \(\{|\xi_j|\le X_1\}\) and \(\{|\zeta_j|\le X_1\}\) cover all phases. So (A3) and (A4) give \(E|b_j(\omega_j)-\frac\lambda2\sin2\omega_j|\le B\bar\varepsilon\) for every j. ∎

Steps 5 and 6 of the text are not used in this proof. It confirms the lemma by a partly independent route.

## 6. Attempts to break the statements

Numerical evidence is not proof. It is used here only to look for errors. All programs are my own; I did not run the author's.

**Tests of the hypotheses**

- **One type is not enough.** For cot1 alone, \(b_j=c_j\sin^2\omega_j\) with \(\sum c_j=0\) satisfies (4.1) with \(\bar\varepsilon=0\). For tan1 alone, \(b_j=c_j\cos^2\omega_j\) does. So neither type alone is enough. The text uses both.
- **Exceptional s.** (2.1) fails for \(s=0\) in (C2), because two points then coincide. The text excludes this case (\(0\in\mathrm{Exc}_K\)), and the test showed the failure.
- **One free site in Lemma 3.1 (i)** would not be enough, because this site can be the exceptional index of Lemma 1.2 (4). The text always has two.

**Numerical tests**

| Statement | Test | Result |
|---|---|---|
| Lemma 1.2 | K = 5, 7, 11, 13, all types, 40 digits | errors ≤ 2·10⁻³⁷; (3) by differences 1.4·10⁻²⁵; second smallest \(E_jK^2/2\) at least 2.8 (needed: 1) |
| Lemma 1.3 | K = 5, 7, 11, random data, also \(\sin\omega_0=0\) | residual 10⁻³⁸; bound for D satisfied |
| 1.1 (c), 1.2 (e), (1.2), (1.3) | N = 5 and N = 35 with K = 5, 7; cot1, tan1, (q,ς), random non-symmetric α | sign relation up to 8·10⁻¹⁵, S symmetric, −1 on slow frequencies; the part on \(D_-\) drops from 0.31 to 10⁻¹⁶ |
| (C2) in Lemma 2.1 | all \(j_1,j_2\) for K = 5, …, 19 | algebra of the correlations correct |
| Lemma 2.1 | one sample of G, m = 22, K = 5 | agreement with independent values up to the sampling noise (0.01 to 0.04) |
| Lemma 3.1 | Monte Carlo, K = 5, 7 | (i) ratio to the bound about 0.008 at most; (ii) convergence for h → 0 |
| Numbers of 4.1 | 482872 exact inequalities | no failure |
| Lemma 4.1, discretised, h → 0 | K = 5, 7, uniform laws | kernel is \(\mathbf R\sin2\omega\) (eigenvalue 10⁻¹⁶, correlation 1.0000000000); next eigenvalue 0.15 to 0.20 for D = 8 to 32; with the normalisation of the supplementary test it is stable at 0.38 (K = 5) |
| Lemma 4.1, discretised, h → 0 | K = 5 with only four anchors and co-anchors | kernel is still \(\mathbf R\sin2\omega\); the next eigenvalue is small; see the supplementary test below |
| Lemma 4.1 with cot1 alone | K = 5, uniform laws, D = 8, 16, 32, 64 grid points per phase | four more eigenvalues that tend to 0 like D⁻⁴ (3.3·10⁻⁴, 1.7·10⁻⁵, 1.0·10⁻⁶, 6·10⁻⁸), as they must: they belong to the exact kernel directions \(c_j\sin^2\omega_j\) above |
| Lemma 4.1 with cot1 and tan1 only (Section 5 above) | the same model, K = 5 | kernel \(\mathbf R\sin2\omega\); next eigenvalue 0.067 for uniform laws (D = 16); with the normalisation of the supplementary test 0.39, 0.36, 0.35 for D = 8, 16, 32 |
| Prop. 5.3 | orbits N = 5 (M = 4, 5), N = 7 (M = 3, 4), all lines, independent phases, scaled quadratic form | smallest eigenvalue 0.011 to 0.013 (h = 0.1) and 0.0010 to 0.0012 (h = 0.03), so of order h²; eigenvector \(\sin2\Psi\) (correlation ≥ 0.9996); next eigenvalue 0.29 to 0.42 |
| Prop. 5.3 with the real block structure | \(\Psi=P(t,\varphi_0)+a_1\varphi_1(+a_2\varphi_2)\), N = 5, 7, a = 0.05 to 0.2, gadget values sampled per block | same picture; next eigenvalue 0.19 to 0.39 |
| Prop. 5.3, step (D) | two primes: N = 35, M = 2 (42875 points), h = 0.3 and 0.15, scaled form | with prime 5 alone or prime 7 alone there are many small eigenvalues close together (h = 0.3: 0.058, 0.059, 0.060, … and 0.066, 0.067, 0.069, …), as expected, since \(\lambda_r\) may be any \(H_r\)-invariant function; with both primes only \(\sin2\Psi\) is left (0.090 and 0.022; correlation 0.992 and 0.996), next eigenvalue 0.28 and 0.059 |
| Cor. 5.4 | explicit weights for 8 functions e on each of 8 orbits (random signs, point masses, functions of Ψ, a slice) with \(\mathrm{avg}(e\sin2\Psi)=0\) | \(\mathcal E[\Omega]=e\) up to an error \(7\cdot10^{-3}\sup\lvert e\rvert\), with \(\lvert\Omega\rvert\le50\,w\sup\lvert e\rvert\) |

"Scaled" means that the form is normalised by its diagonal. Without this scaling, small orbits have additional small eigenvalues that belong to single points with few resonant lines. They are a finite-size effect, and the proposition excludes them by the smallness of ϖ. For the same reason a few points had no resonant line at all in four runs (blocks of dimensions 2 and 3 with h = 0.03, and one prime alone for N = 35). Each such point adds an eigenvalue 0, which I left out of the table.

**Supplementary test: Lemma 4.1 with only four anchors and co-anchors (partial)**

The first version of this report gave "gap about 10⁻⁸" for this case. That number had not converged, and I withdraw it. With plain sampling it falls from 2.2·10⁻⁸ to 3·10⁻⁹ when D goes from 8 to 64. Plain sampling also puts too few samples near \(\pi\mathbf Z\) and \(\pi/2+\pi\mathbf Z\): in the normalised form used below, at D = 16, five times as many samples changed the value from 0.026 to 0.069. I repeated the test with importance sampling of these regions and with grid points placed there. The form is now normalised by the same form without the cross terms between different sites. K = 5; four sites are anchors and co-anchors, the fifth is neither; \(\lvert\cot\rvert,\lvert\tan\rvert\le40\). The smallest eigenvalue other than 0 was:

| Types | Mass of each anchor near \(\pi\mathbf Z\), and near \(\pi/2+\pi\mathbf Z\) | D = 15 | D = 30 | D = 60 | D = 120 | D = 240 |
|---|---|---|---|---|---|---|
| cot1, tan1 | 3 % | 4.3·10⁻⁴ | 1.8·10⁻⁴ | 1.0·10⁻⁴ | 5.5·10⁻⁵ | 5.3·10⁻⁵ |
| cot1, tan1 | 20 % | not run | 6.6·10⁻⁴ | 3.7·10⁻⁴ | 2.8·10⁻⁴ | 2.7·10⁻⁴ |
| all types | 3 % | 0.0156 | 0.0083 | 0.0064 | not run | not run |
| all types | 20 % | not run | 0.0224 | 0.0177 | 0.0170 | not run |

- In every case the kernel is \(\mathbf R\sin2\omega\) (correlation at least 0.9999999996). So the test shows no problem with Lemma 4.1.
- In rows 1, 2 and 4 the value settles at a positive number. In row 3 it was still falling when I stopped the test, so this row says nothing about the size of the gap. Coarse grids overestimate it.
- What I had not expected is how small the gap is for cot1 and tan1 alone. I looked at the eigenvector for 3 % and D = 60. On the anchors it is close to \(\lambda\sin2\omega\) near \(\pi\mathbf Z\) and to \(\lambda'\sin2\omega\) near \(\pi/2+\pi\mathbf Z\), with λ and λ' of opposite signs. In Section 5 this direction is excluded only by the comparison in step (5). That step uses the region in between, where the energies are smaller than at the anchors by a factor of 10² to 10³. So a small gap fits the proof, which loses a power of Λ there. Lemma 4.1 claims no more than a bound that is polynomial in Λ.

Programs and logs are in `checks/independent-proof-audit-a`: `chk_sec1.py` (Lemmas 1.2, 1.3), `chk_wave.py` (1.1 to 1.3, Lemma 1.1), `chk_c2.py` and `chk_gadget.py` (Lemma 2.1), `chk_31.py` (Lemma 3.1), `chk_numbers.py` (4.1), `chk_static.py` and `chk_static2.py` (Lemma 4.1), `chk_static3.py` (cot1 alone), `chk_static8.py`, `chk_static9.py` and `look.py` with the module `chk_static_s.py` (supplementary test), `chk_orbit3.py`, `chk_orbit4.py`, `chk_orbit5.py` (Proposition 5.3; they use the matrix builder in `chk_orbit2.py`), `chk_weights.py` (Corollary 5.4). `chk_static4.py` to `chk_static7.py` are unconverged steps towards the supplementary test. `chk_orbit.py` (form without scaling) and `chk_lp.py` (Corollary 5.4 as a linear program) are earlier attempts. On small orbits the finite-size effect dominates them, and I draw no conclusion from them.

## 7. How Sections 6 to 9 use this part

I checked only that the hypotheses of my part are satisfied where it is used. I found no mismatch.

| Used statement | Place | Hypotheses there |
|---|---|---|
| Remark 2.2 | 6.2; 8.2 (f) for N' and NN' | N, N' and NN' have a prime factor for which the gadget is built |
| (S3) | 6.2, 6.4 | bounded functions with Lipschitz constant B; in 6.4 configuration (C1) |
| (S1), (5.3), Lemma 5.2, Cor. 5.4 | 6.3 | \(\varpi\le2/B_*\le1/B_5\) once \(B_*\ge2B_5\); \(2B_5\theta_0\le1\) |
| (S2) | 6.6 | same Ψ and h |
| Lemma 1.3 | 6.8 | (1.4) at the points with \(R_r\ne0\), by the choice of \(v'\) |
| (3.5) | 6.1, 6.3, 8.2 (a), (g) | data with (D1), (D2), (D4) |
| Lemma 3.1 | 8.2 (e) | families regular with respect to Λ', by (8.11) |
| Lemma 0.2 | Section 9 | uniform convergence |

## 8. Limits of this audit

- I did not referee Sections 6 to 9, the literature claims in Section 10, or the author's programs.
- I did not look at reports of the author's own readers or at the other proof of the statement.
- The numerical tests use small orbits and sampled phases. They do not reach the range of parameters of the proof. Two optional runs were stopped unfinished: Proposition 5.3 for N = 35, M = 3, and the last refinements of the supplementary test in Section 6. No verdict depends on them.
