*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `RESULT-LARGER-P.md` (Theorem B' with Sections 3 to 6, and the quoted facts (V0) to (V3)). Findings 1 to 5 are carried out in the published version; finding 6 needs no change. sha256 of the original report: da8ca7570febd6afb44c5bf033753d20a19e0d85684e3d99a4d7df16ce704446.*

# Audit A of `RESULT-LARGER-P.md`: Theorem B' and its proof

**Object.** `RESULT-LARGER-P.md` in the audited version of 30 December 2026, 134217 bytes, sha256 `9c41fb13977625038d81feb8b017ad96c8aa211b4b3eb53dfdc5a7cc21269151` (checked).
**[V3].** Version 3 of `RESULT.md`, sha256 `7397016b26e1e7fc9e8ab693957ef1badc1cfbd5f824e7c7ccc9500f0c93c022` (checked).
**BS.** B. Bringmann, G. Staffilani, arXiv:2505.22478v2 (22 December 2026); source and PDF taken from arXiv.
**My part.** Theorem B' with Sections 3 to 6 (Lemmas 2 to 5, Proposition 6, Lemma 7); the facts (V1), (V2), (V3), and (V0), which Lemma 2 also uses; the statements about Theorem B' in Sections 0, 8 and 9.
**Date.** 30 December 2026. I did not look for the reports of the other auditors.

Notation is that of the object: \(\Lambda=\log R\), \(E_p\le E=\Lambda^e\), \(\nu\), \(r_0\), \(\varrho=E^{-1}\Lambda^{-10\delta}\), \(S=E^{(3p+5)/4}\Lambda^{60\delta}\), \(n_{\max}=\Lambda^{1-2\delta}\), \(d_i\), \(a=\frac{p-1}{p+1}\), \(h=\frac2{p+1}\).

---

## 1. Result

I found no error and no gap. I re-derived every step of Sections 3 to 6 line by line, in four separate passes. I also derived the localized Morawetz estimate in a second way, and recomputed all exponent conditions in exact arithmetic on the whole parameter region.

| Statement | Verdict |
|---|---|
| (V1) exponential moments, quoted from [V3] Lemma 1 | VALID |
| (V2) = (G1), (G2), quoted from [V3] Lemma 2, resting on BS Prop. 4.1 and 4.2 | VALID |
| (V3) peaks, quoted from [V3] Lemma 5 | VALID |
| Lemma 2 (good event) | VALID |
| (3.1), (3.2) and Lemma 3 | VALID |
| Lemma 4 (localized interaction Morawetz estimate) | VALID |
| Lemma 5 (one cell) | VALID |
| Proposition 6 (Steps 1 to 7) | VALID |
| Lemma 7 (exponents) | VALID |
| Theorem B', case \(1<p<5\) and case \(5\le p\le6\) | VALID |
| Statements about Theorem B' in Sections 0, 8, 9 | VALID (8(a) to 8(e) are heuristics, and the text says so) |
| **My part as a whole** | **VALID** |

---

## 2. Findings

None of these is an error, and the proof does not need any of them. For all six the severity is "wording only", and the changes are optional.

1. **Section 1, after (V2).** The bound for \(P_{>N}u\) is quoted "for \(N\ge1\)"; [V3] (2.1) states it for dyadic \(N\). The proof is the same for real \(N\), and Section 3 uses it only for the dyadic number \(K=d_i\Lambda^{1/2}\). *Text:* "for dyadic \(N\ge1\) ([V3] (2.1)); the same proof works for real \(N\ge1\)".
2. **Section 5, Step 3, "As \(3d'\le d\)".** This needs \(\mathsf q\ge4\), that is \(\Lambda^\delta\ge4\). It holds for \(R\ge R_0(\delta)\) and could be said. With \(\delta\) near \(10^{-4}\) it forces \(\Lambda\ge4^{10^4}\), so Theorem B' is a purely asymptotic statement. The text claims nothing else.
3. **Section 5, Step 1.** Add: "different elements of \(\mathcal C\) are disjoint, so they get different times".
4. **Section 5, Step 7.** Add: "\(\mathsf m\) is piecewise continuous in \(t\); measurability of \(t\mapsto c(t)\) is not needed, because the pointwise bound has a finite sum of continuous functions on the right".
5. **Section 0, Idea (2).** "The excess, summed over all visited cells, is at most \(C\Lambda\)" is true, but only as a result. The good event gives it for admissible families, and Steps 3 and 4 then show that the relevant families are admissible. *Text:* "summed over any admissible family of visited cells".
6. **Section 4, Lemma 5.** The constant depends on \(\delta\) through \(n_1\). The text says so, and it is harmless. Section 4.2 below gives a variant in which no power of \(C\) appears.

---

## 3. What was re-derived

### 3.1 The quoted facts

**(V0)** ([V3] Lemma 0). I read the proof: Galerkin flow, Liouville, moment bounds uniform in the truncation, Gronwall, limit with bounded weights. It is correct for all \(p>1\).

**(V1).** Quoted exactly. For \(0\le s\le\beta_0=\min(\frac18,\frac1{2(p+1)})\) the measure \(e^{sQ}\mu^{(M)}\) has the density \(e^{-q/4-W_s}\), \(q=\int(|\varphi|^2+|\varphi_x|^2)\). \(W_s\) is even and convex for two reasons:
- with \(m=\rho(\xi/K)\) one has \(\xi^2m^2+K^2(1-m)^2\le\xi^2\), since \(m<1\) only for \(|\xi|\ge K\);
- \(s\chi\le\frac1{p+1}\).

So BS Lemma 3.9 applies (even convex potential, positive definite form, linear functional, exponent \(\ge1\)). It gives \(\mathbb E_{\nu_s}Q\le CK|\{\chi\ne0\}|\). Integrate in \(s\), then use Fatou. The constants do not depend on \(L'\), \(K\), \(\chi\) or the number of intervals.

**(V2).** [V3] allows \(\delta\le\frac1{1000}\), the object \(\delta\le\frac\gamma{1000}\), which is the same for \(p\ge5\) and smaller otherwise.
- BS Prop. 4.1 holds for \(p>1\), \(T\ge1\), \(R\ge10\), \(\lambda>0\), \(L\ge10\), with the bound \(C(\log(T+R)+\lambda)^{2/(p+3)}+C(TR)^{-20}\lambda^{1/2}\) outside probability \(Ce^{-c\lambda}\).
- BS Prop. 4.2 holds for \(p>1\), \(\alpha,\beta\in[0,1)\), \(2\alpha+\beta<\frac12\).
- They are used on \(|x|\le2^kR\) with \(\lambda=C'\log(2^kR)\) and \((\alpha,\beta)=(\frac15,0)\), \((0,\frac12-\delta)\). Both pairs are allowed, and the sum over \(k\) gives \(CR^{-10}\).
- I read the BS proofs on which they rest: Prop. 3.1 with Remark 3.11, Lemmas 3.5 and 3.8, Theorem 1.3, Cor. 3.10, and (4.8)-(4.11) with \(N_r\sim r^{(p-1)/(p+3)}\). The only condition that appears is \(\beta+2\gamma<\frac12\), for every \(p>1\). Nothing uses \(p\le5\).
- *Independent check of the exponent \(\frac2{p+3}\) at a fixed time.* Take (V1) on an interval of length 2 around \(x_0\) with \(K\approx\epsilon m^{(p+3)/2}\). By Gaussian domination \(|P_{>K}\varphi|\le1\) there, outside probability \(CK^Ce^{-cK}\). If \(|\varphi(x_0)|\ge m\), then (V3) for \(P_{\le K}\varphi\) gives \(Q\ge cm^{(p+3)/2}\). For small \(\epsilon\) this yields \(\mathbb P(|\varphi(x_0)|\ge m)\le C\exp(-cm^{(p+3)/2})\), which is the tail behind (G1).

**(V3).** Take an interval of length \(r=\mathsf m^{-(p-1)/2}\) that ends at a maximum point. Either \(|f|\ge\mathsf m/2\) on it, or \(|f|\) drops from \(\mathsf m\) to \(\mathsf m/2\) and Cauchy-Schwarz applies. The length condition holds at all three places of use:
- Lemma 3(c): \(\mathsf m\ge1\), length \(\ge d\ge2\);
- Step 4(iii): \(\mathsf m\ge\frac m{12}\ge\frac1{24}\Lambda^{-\delta}\), length \(3d_0\);
- Step 7: \(\mathsf m'\ge\frac12\Lambda^{-\delta}\), length \(d_i\).

### 3.2 Section 3 and Lemma 2

- *Scaling.* \(V\) solves (NLS). All three parts of \(Y_c\) scale with \(\nu\); \(\nu^{-1}E_p=\Lambda\); \(\nu\Lambda^{-1/2}=r_0^{(p+1)/2}\); \(K\ell=d^2\). The interval \([-2X_R,2X_R]\) is shorter than the period \(2\pi L'\Lambda^{1/2}\ge8\pi X_R\).
- *Moments.* With \(\beta_1=\beta_0/5\) (at most 5 overlaps) and \(\beta_1C_2=5C_1\), \(\mathbb E\prod_{c\in A}\exp(\beta_1\nu^{-1}(Y_c-C_2\nu d^2))\le1\) for every finite set \(A\). Then \(\prod_{\mathcal C}\max(1,x_c)\le\sum_{A\subset\mathcal C}\prod_Ax_c\) costs only \(2^{\#\mathcal C}\le2^{n_{\max}}\). The potential part is the same with \(K=1\), and Cauchy-Schwarz joins the two.
- *Count.* At most \(R^3\) first cells, \(2^{A'+n}\) sequences \((a_j)\) with \(\sum a_j\le A'=n+2\Lambda^{1-\delta}\), and \(2^{a_j+2}\mathcal D\) choices for each next cell. The logarithm of the total is \(3\Lambda+C\Lambda^{1-\delta}+C\Lambda^{1-2\delta}\log\Lambda\le4\Lambda\). This is where \(n_{\max}\log\mathcal D\ll\Lambda\) is needed.
- *Times.* Invariance is used only at the at most \(TR^{200}+1\) net times. Between them (G2) gives changes \(\le R^{-30}\) of the whole sum, tails of the kernels included.
- *Dependence on the solution.* (G3') holds on one event for all admissible sets, all \(i\) and all \(t\) at once. So the sets may be chosen after the solution is known, and may depend on the path and on the future.

### 3.3 (3.1), (3.2), Lemma 3

- (3.1): \(\nu d_{I_0}^2\le E\Lambda^{(p+3)e-1+82\delta}\le E\), since \((p+3)e\le\frac9{10}\).
- (3.2): \(\frac2{p+3}-\frac1{p-1}=\frac{2e_p}{p+3}\) and \(\frac14-\frac1{p-1}=\frac{e_p}2\). So \(|P_{>d}V|\le CE^{1/2}d^{-1/2}\Lambda^{3\delta/2}\le C\Lambda^{-0.0128+1.5\delta}\le\Lambda^{-2\delta}\) for \(\delta\le10^{-3}\).
- Tails: \(d\cdot d\ge\Lambda^{0.11}\), so they are \(O(\Lambda^{-\infty})\). They are absorbed by \(r_0d,\nu d^2\ge\Lambda^{-1}\); this uses \(E_p\ge1\), i.e. \(p\ge5\).
- Lemma 3(b): \((r_0^{(p+1)/2}d)^h=r_0d^h\) and \(a+h=1\). Lemma 3(c) uses \(p\le9\).
- Lemma 3(d): \(F=P_{\le d}(\mathsf f(V)-\mathsf f(v))-P_{>d}\mathsf f(v)\) with \(\mathsf f(z)=|z|^{p-1}z\). Only \(\mathsf f\in C^1\) is used, so the lack of smoothness of the power plays no role. Both terms give \(d^{-1}\hat Y_c^{1/2}\) times \(1+\sup|v|^{p-1}\).

### 3.4 Lemma 4

I derived the conservation laws, \(\mathcal T\), \(G\) and \(\frac{d\mathcal M}{dt}\) independently and got the same formulas.
- *Main terms.* \(2\varrho_v\mathcal T-4j^2=(\partial_x\varrho_v)^2-\varrho_v\partial_x^2\varrho_v+\kappa|v|^{p+3}\), \(\kappa=\frac{2(p-1)}{p+1}\). After one integration by parts the main terms are \(2(\partial_x\varrho_v)^2+\kappa|v|^{p+3}\), both with the good sign.
- *Error terms.* Each one is bounded as stated: \(d^{-1}M\mathsf E\), \(d^{-2}M^{3/2}\mathsf E^{1/2}\) and \((M\mathsf E^{1/2}+d^{-1}M^{3/2})\|F\|\).
- *Forcing.* The term \(\partial_x\mathrm{Re}(\bar vF)\) in \(G\) is integrated by parts, so no derivative falls on \(F\). \(F\in C^1\) in \(x\) is enough.
- The change against [V3] Lemma 4 (\(d^{-2}M^{3/2}\mathsf E^{1/2}\) in place of \(d^{-3}M^2\)) is correct. It comes from leaving \(\int(\zeta^2)'\varrho_v\partial_x\varrho_v\) as it is.

A second derivation is in Section 4.1.

### 3.5 Lemma 5

- \(\Phi_c\le C\varrho E+C\varrho^{3/2}E^{1/2}d^{-1/2}\le C\Lambda^{-10\delta}\); the second term needs \(10\delta\le\frac1{34}\).
- \((M_c\hat Y_c^{1/2}+d^{-1}M_c^{3/2})\,d^{-1}\hat Y_c^{1/2}=\Phi_c\) exactly. So the forcing term reproduces \(\mathsf Q\) on a larger cell with the factor \(\Lambda^{-10\delta}\).
- Each step uses two enlargements (Lemma 4, then Lemma 3(d)). There are \(n_1=\lceil2/\delta\rceil\) steps between \(\frac54\) and \(\frac74\), and \(\Lambda^{-10\delta n_1}\le\Lambda^{-20}\) beats the trivial bound \(C|I|E^2\).

### 3.6 Proposition 6

**Step 1.** \(|z_{j+1}-z_j|\le|\Delta y|+4\mathcal D\). Total cost \(\le\Lambda^{1-2\delta}+n_{\max}\log5\le\Lambda^{1-\delta}\). Each jump of the path is used at most once.

**Step 2.** The density cannot be large at all scales. At \(i=I_0\) the energy bound gives mass \(\le Cd^aE^h+Cr_0d\), and \(d_{I_0}^h\ge E^{1+h}\Lambda^{40h\delta}\) with \(40h\ge\frac{80}7>11\).

**Step 3.**
- \(\mathsf n(t_0)^2\ge\frac14\varrho d'\), because \(d^{-2}E\ll\varrho d'\).
- \(\tau_i\le S\Lambda^{-5\delta}<S\), by the minimality of \(I_0\).
- The change of \(\mathsf n\) is \(\le(Cc_1+C\Lambda^{-9\delta})(\varrho d')^{1/2}\). So \(c_1\) is chosen after \(C\), and then \(R_0\).
- \(e_{c'}\ge c\varrho^{(p+1)/2}d'\) on \(I\), since \((\varrho/r_0)^{(p+1)/2}\) beats \(d/d'\le\Lambda^\delta\).
- The counting argument is not circular. *Every* subset with at most \(n_{\max}\) elements is admissible by Step 1, so its number of elements is at most the right side of (5.2). If that is \(\le\frac12n_{\max}\), a larger \(\mathcal C_i\) would contain a subset with one element too many.

**Step 4.**
- (5.4) is correct in both cases \(r(t)=r_m\) and \(r(t)<r_m\).
- \(|\frac{d\mathsf n}{dt}|\le Cr^{-1}\hat Y_c^{1/2}\) needs \(\frac{2(p-1)}{p+3}\le\frac{10}9<\frac{15}8\).
- \(\nu d_0^2\le4E^{-5}\) is negligible against \(\hat Y_c\ge c\Lambda^{-5\delta}\), so \(e_c\ge\frac12\hat Y_c\).
- \(\max(A|I|,B^2/|I|)\ge A^{1/2}B\) gives \(2^{-3j/2}m^{-(p-5)/2}\). The case \(I=J\) gives at most \(CE\Lambda^{5\delta}\) cells and is dominated.

**Step 5.** The Hoelder exponents \(1-\beta\) are \(\frac{p-5}{2(p+1)}\), \(\frac{p-2}{p+1}\), \(\frac12\), \(1\), and \(a\), \(1\) for \(\mathsf N\). \(\beta\le1\) in the first one is exactly \(p\ge5\).

**Step 6.** This is Lemma 7.

**Step 7.** Finitely many \(i\), at most \(C(\log\Lambda)^2\) types, and weights \(2^{-j}m^{-(9-p)/2}\le4\Lambda^{2\delta}\). The worst total is \(C(\log\Lambda)^2S\Lambda^{-6\delta}+CS\Lambda^{-4\delta}\le S\Lambda^{-2\delta}\).

### 3.7 Lemma 7

- *Region.* For fixed \(p\) the region in \((\log d_i,\log n)\) and \((\log m,\log2^j,\log n)\) is a polygon or polyhedron. All exponents are affine, so it is enough to check the vertices.
- *Exact check.* I recomputed everything without using the author's script, with \(\delta\) as a symbol: 132 conditions on each of \([5,\frac{21}4]\) and \([\frac{21}4,6]\). They are (5.2), (5.5), (5.7), (5.8), (d), and the side conditions of Section 3 and of Steps 2 to 4. For \(\delta=10^{-4}\) all strict conditions hold for all \(p\in[5,6]\) (rational arithmetic, root counting in \(p\)).
- *Table and claim.* All entries, the monotonicity in \(p\), \(b_1(P_1)=\frac{3p+5}4\), and the slope \(-\frac{p+19}{4(p+1)}\) are correct.
- *Losses.* The \(\Lambda\)-exponent in (5.2) is at most \(102.5\delta\) (text: 103). In \(\mathsf B_1\) it is \(41\cdot\frac{15}{14}+\frac{103}{14}\le52\), against the target \(54\).
- *Room.* Some conditions have room only in \(\delta\), not in \(E\): \(\mathsf B_1\) at the longest cells, Step 2 at \(i=I_0\), \(\varrho E\), and \(\tau_i<S\). These are fixed by the design of the powers 10, 40, 60 and hold for every \(\delta>0\). Among the others the smallest margin is \(E^{9/112}\) (\(\mathsf B_2\) at \(P_2\), \(p=6\)), i.e. \(\Lambda^{0.0080}\).
- *Is \(\delta\) absolute?* Yes. It is fixed by finitely many conditions on exponents, which contain neither \(T\), \(A_0\) nor any constant \(C\).

**Where \(p>6\) fails** (exact conditions with \(\delta\to0\)):

| \(p\) | first failure of |
|---|---|
| 6.01664 | \(\mathsf B_2/d_0^2\) in (5.8), at \(P_2\) (\(m\approx1\), \(j=0\)) |
| 6.0373 | \(\mathsf B_2/d^2\) in (5.7), shortest cells of the second kind |
| 6.0464 | \(\mathsf B_2/d_0^2\) in (5.8), narrow peaks |
| 6.0726 | \(\mathsf N\) in (5.8) |
| \(2+\sqrt{17}=6.1231\) | the longest cells: \(\nu d_{I_0}^2\le E\), \(d_{I_0}\le\Lambda^{1/2}\) |
| 6.2436 | (5.5) \(\le\frac12n_{\max}\) |

This agrees with the Remark after Lemma 7 and with Section 8(a).

### 3.8 Order of the constants, Theorem B'

The order is \(\delta\) (absolute) \(\to A_0(p,T,\delta)\to\) constants \(C\) of Lemmas 3 to 5 \(\to c_1\to C\) in (5.2), (5.5) \(\to R_0(p,T,\delta)\). No constant is used before it is chosen.

- *\(1<p<5\).* (G1) gives \(\mathcal G_R\le CT\Lambda^g\), \(g=\frac{2(p-1)}{p+3}<1\), and \(\kappa=\frac{5-p}{2(p+3)}\).
- *\(5\le p\le6\).* \(S\le\Lambda\le\Lambda T\) by (d), so \(T\ge1\) is arbitrary. At most \(2\Lambda T/S\) intervals cover \([0,\Lambda T]\), and properties (i), (ii) of \(\mathcal G_R\) apply. On each interval either the expression is \(\le0\), or its cost is at most the gain \(\le\kappa_0\Lambda^{1-2\delta}\); then (5.1) holds and Proposition 6 applies. The total is \(8pT\Lambda^{1-2\delta}\le\Lambda^{1-\delta}\), so \(\kappa=\delta\) is absolute.
- \(L\ge4R^2\) is used in (V2) and for the period.
- There is no hidden smallness or genericity assumption. Only \(\mathrm{Law}(u(0))=\mu_L\), \(L\ge4R^2\) and \(R\ge R_0\) are used.

### 3.9 Statements in Sections 0, 8 and 9

- *Section 0.* (0.4) for \(p\le5\) follows from (G1) as stated. Theorem B' with \(T=1\) gives (0.4).
- *8(a).* \(\lambda\ge p+3\) is equivalent to \(p\le2+\sqrt{17}\), and 6.016 is correct.
- *8(b).* \(3p^2-18p-17<0\) is equivalent to \(p<3+\frac23\sqrt{33}=6.829\ldots\). For \(p=7\) one gets \(E^{6.5}\) against \(E^6\), as stated.
- *8(c).* The numbers are consistent: the sound crossing time \(E^{6.5}D^{-5.5}\ge E^6\) gives \(D\le E^{1/11}\).
- *8(e).* The bound for \(\pi(G)\) follows from (0.5) with \(G=\Lambda^{1-\kappa}\).
- *Section 9.* Item (2) describes the proof correctly. The attribution of the identity is correct: F. Planchon, L. Vega, arXiv:0712.4076v2 (1 August 2008), Theorem 2 (\(n=1\)); J. Colliander, M. Grillakis, N. Tzirakis, arXiv:0807.0871v2 (8 July 2008), Theorem 1.2. For \(\zeta=1\), \(F=0\) the object's \(2\frac{d\mathcal M}{dt}\) is exactly the left side of Planchon-Vega's identity with \(u=v\), \(\varepsilon=1\).

---

## 4. Second derivations

### 4.1 The most critical step: the Morawetz estimate in two-particle form

I consider Lemma 4 (with Lemma 5) the most critical step, because all of the gain over a pointwise bound comes from it. The following derivation does not use the one-particle conservation laws.

Let \(w(x,y)=v(x)v(y)\), \(D=\partial_y-\partial_x\), \(D_+=\partial_y+\partial_x\), \(\theta=\mathrm{sgn}(y-x)\zeta(x)\zeta(y)\). Then
\[
iw_t+\Delta w=\mathcal Vw+\mathsf G,\qquad \Delta=\tfrac12(D^2+D_+^2),\quad \mathcal V=|v(x)|^{p-1}+|v(y)|^{p-1},\quad \mathsf G=F(x)v(y)+v(x)F(y),
\]
and \(2\mathcal M=\mathrm{Im}\iint\theta\,\bar w\,Dw\). Integration by parts in \(D\) and \(D_+\) gives
\[
2\frac{d\mathcal M}{dt}=\underbrace{\iint D\theta\,|Dw|^2+\iint D_+\theta\,\mathrm{Re}(D\bar w\,D_+w)-\tfrac14\iint D\theta\,(D^2+D_+^2)|w|^2}_{\text{linear part}}\;\underbrace{-\iint\theta\,(D\mathcal V)|w|^2}_{\text{potential}}\;+\;\underbrace{2\iint\theta\,\mathrm{Re}(D\bar w\,\mathsf G)+\iint D\theta\,\mathrm{Re}(\bar w\,\mathsf G)}_{\text{forcing}} .
\]
The terms with \(|D_+w|^2\) cancel. Moreover
\[
D\theta=4\delta(y-x)\zeta(x)\zeta(y)+(D\theta)_{\rm reg},\qquad (D\theta)_{\rm reg}=\mathrm{sgn}(y-x)\big(\zeta(x)\zeta'(y)-\zeta'(x)\zeta(y)\big).
\]

- *Diagonal part.* \(Dw=0\) for \(x=y\), so \(\delta\) does not see \(|Dw|^2\). From the third term it gives \(-4\int\zeta^2\varrho_v\partial_x^2\varrho_v=4\int\zeta^2(\partial_x\varrho_v)^2+4\int(\zeta^2)'\varrho_v\partial_x\varrho_v\).
- *Potential.* It equals \(2\kappa\int\zeta^2|v|^{p+3}+\kappa\iint\mathrm{sgn}(y-x)\zeta(x)\zeta'(y)\varrho_v(x)|v(y)|^{p+1}\), and the second term is \(O(d^{-1}M\mathsf E)\).
- *Regular part.* \((D\theta)_{\rm reg}\) and \(D_+\theta\) are \(O(d^{-1})\), so the first two terms are \(O(d^{-1}M\mathsf E)\). \((D\theta)_{\rm reg}\) vanishes on the diagonal, hence it is Lipschitz with gradient \(O(d^{-2})\). So \(-\frac12\iint(D\theta)_{\rm reg}\Delta|w|^2=O(d^{-2}M\int|\partial_x\varrho_v|)=O(d^{-2}M^{3/2}\mathsf E^{1/2})\).
- *Forcing.* The diagonal gives \(8\int\zeta^2\varrho_v\mathrm{Re}(\bar vF)\). In total it is \(O((M\mathsf E^{1/2}+d^{-1}M^{3/2})\|F\|)\).

Dividing by 2, \(\frac{d\mathcal M}{dt}=2\int\zeta^2(\partial_x\varrho_v)^2+\kappa\int\zeta^2|v|^{p+3}+\text{errors}\), with the same main terms, signs and error bounds as in Lemma 4. With \(|\mathcal M|\le M^{3/2}\mathsf E^{1/2}\) this is Lemma 4 again.

### 4.2 Lemma 5 by a pigeonhole argument

Let \(q_j\), \(\mathsf A\), \(n_1\) be as in the text, so \(q_j\le C\mathsf A+C\Lambda^{-10\delta}q_{j+2}\), and \(q_j\) is nondecreasing.
- If \(q_{j+2}\ge\Lambda^{8\delta}q_j\) for all even \(j\le2n_1-2\), then \(q_0\le\Lambda^{-8\delta n_1}q_{2n_1}\le C\Lambda^{-16}|I|E^2\le|I|\Lambda^{-10}\).
- Otherwise \(q_{j+2}<\Lambda^{8\delta}q_j\) for some even \(j\). Then \(q_j\le C\mathsf A+C\Lambda^{-2\delta}q_j\), so \(q_0\le q_j\le2C\mathsf A\).

### 4.3 The tail bound in Lemma 2

For any numbers \(x_c\), \(\sum_{\mathcal C}(x_c)_+=\max_{A\subset\mathcal C}\sum_Ax_c\). With \(x_c=Y_c-C_2\nu d^2\), a union bound over the \(2^{\#\mathcal C}\) subsets and Chernoff's inequality with (V1),
\[
\mathbb P\Big(\sum_{c\in\mathcal C}(Y_c-C_2\nu d^2)_+>\tfrac14A_0E_p\Big)\le2^{\#\mathcal C}\exp\big(-\tfrac{\beta_1}4A_0\Lambda\big).
\]
The same holds for the potential part. This is the bound of the text, up to a factor 2.

---

## 5. Attempts to break the theorem

All of them fail, for the reasons given. Numbers are for \(p=6\).

1. **One peak of nearly maximal height that stays.** The boundary term for one shortest cell is \(\mathsf B(d_0,1)=E^{2.94}\), against \(S=E^{5.75}\). So such a peak cannot persist for the time \(S\).
2. **A moving chain: a new peak of height 1 per unit of time, each in a new cell.** This is the case \(n=S\), allowed by (5.5). The boundary terms give \(\mathsf B(d_0,S)=E^{3.35}\ll S\). The remaining term is \(S\varrho E=S\Lambda^{-10\delta}\): at density \(\le\varrho\) the rate of peaks is at most density times energy.
3. **Many small peaks in one cell.** \(\mathsf Q_c\) counts all of them, and Lemma 5 bounds their sum, not only the largest.
4. **Clusters of density \(D/E\).** Their potential energy limits the length to \(E^{(p+3)/2}D^{-(p+1)/2}\le d_{I_0}\). They fall into the classes \(i\ge1\), and there are few of them by (5.2).
5. **Narrow peaks.** The true cost in energy times time is \(2^{-j}m^{-(p-5)/2}\), larger than the bound \(2^{-3j/2}m^{-(p-5)/2}\) that the proof uses.
6. **Wandering inside the window \(\mathcal D\) at no cost.** A path can then visit far more than \(n_{\max}\) cells of size \(d_0\). The proof does not assume the contrary: it applies (G3') to subsets with at most \(n_{\max}\) elements and only then bounds the number of visited cells with a peak.
7. **Constants and plane waves.** They make the term \(d^{-1}M\mathsf E\) in Lemma 4 sharp up to constants, but do not violate it.
8. **Supremum over random paths.** The good event contains neither \(y\) nor \(J\). On it, Proposition 6 is a deterministic statement for every path with (5.1) and every \(J\). So the bound for \(\mathcal G_R\) is pathwise, and no union bound over paths is needed.

---

## 6. Computations

The programs are in `checks/larger-p-audit-a`. The first group is exact; the second is numerical evidence only and is not used in any verdict.

*Exact (rational arithmetic, root counting):*
- `lemma7_exact.py`, `delta_fixed.py`, `margins.py`: all exponent conditions, with \(\delta\) symbolic and with \(\delta=10^{-4}\), and the margins (these at rational sample points \(p\)).
- `table_claim.py`: table and claim of Lemma 7.

*Numerical:*
- `pgt6.py`: the values of \(p\) in the table of Section 3.7.
- `morawetz_identity.py`: \(\frac{d\mathcal M}{dt}\) computed directly and by the formula of Lemma 4, with cut-offs and with \(F\) from the frequency projection. Relative difference \(\le6\cdot10^{-15}\) (\(p=5,\,5.3,\,5.7,\,6\); 12 data sets).
- `two_particle.py`: the formula of Section 4.1. Relative difference \(\le2\cdot10^{-15}\) (9 data sets).
- `lemma4_dynamic.py`: Lemma 4 along 120 solutions with \(F=0\) (chirps, collisions, random data, constants). The ratio of the two sides without the constant is at most 0.46.
- `lemma3_test.py`: Lemma 3(a), (d) and (V3) on 4000 random functions. All ratios stay bounded.
- `v1_gauss.py`: the Gaussian part of (V1) by determinants. \(\log\mathbb E/(K|\mathrm{supp}\,\chi|)\) lies between 0.067 and 0.083, independent of \(K\), \(L\) and the number of intervals.

The author's three programs (`check_exponents.py`, `check_identities.py` and `lemma6_check.py` in the folder `checks`) also run and give what the text says.

---

## 7. Limits of this audit

- Section 2 was used only through properties (i) and (ii) of \(\mathcal G_R\), which I checked. Proposition 1, (V4) to (V6), Section 7 and Theorems A', C' to I' belong to the other auditors.
- From BS I checked the statements and proofs named above, not the parts that Theorem B' does not use.
- The heuristic parts of Section 8 were checked only for consistency of the numbers.
- Theorem B' for \(6<p<6+\epsilon\) is not claimed in the text and was not checked beyond the exponents.
