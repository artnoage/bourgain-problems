*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `RESULT-LARGER-P.md` (Sections 1 and 2, and Theorems A', C', D' and E'). The three findings are carried out in the published version. sha256 of the original report: cfde0edf9b43c8443dc51441e1b601c1764b72a9d6fce2da9a8263fea3026aae.*

# Audit B of `RESULT-LARGER-P.md`: Sections 1 and 2, Theorems A', C', D' and E'

Object: `RESULT-LARGER-P.md` in the audited version of 30 December 2026, sha256 `9c41fb13977625038d81feb8b017ad96c8aa211b4b3eb53dfdc5a7cc21269151`.
My part: Section 1, Section 2, and the proofs of Theorems A', D', E' in Section 7. Theorem B' is taken as given.
Read completely: the object, version 3 of `RESULT.md` (sha256 `7397016b...93c022`, called [V3]), and BS = arXiv:2505.22478v2 of 22 December 2026 (PDF and TeX source). Date of this report: 30 December 2026.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Section 1, quotations (V0)-(V6) and from BS | VALID (finding 1: one sentence goes beyond its source; it is true) |
| Definition (0.3), properties (i)-(iv) | VALID |
| Remark "the criterion of [V3] is a special case" | VALID |
| Growth function: (phi1)-(phi3), (2.1)-(2.3) | VALID |
| Proposition 1 | VALID |
| Theorem C' (convergence) | VALID |
| Theorem A' (given Theorem B') | VALID |
| Theorem D': (D1); "the limit is in Y_p"; (D2); (D3) | VALID, each of the four |
| Theorem E': (E1); (E2) | VALID, both |
| Paragraph after Theorem E', and the sentence on BS Prop. 5.4 | VALID (the sentence is correct) |
| **The part as a whole** | **VALID** |

I found no gap and no wrong statement. No proof in my part has to be changed. The three findings are editorial and optional.

## 2. Findings

**Finding 1 (cosmetic). Section 1, last sentence of (V5).** The text cites "[V3], after (4.5)" for solutions of at most polynomial growth, for \(\partial_xP_{\le N}f\), and for the pointwise equation. [V3] says this only for growth like a power of \(\log|x|\), and only that \(P_{\le N}f\) is smooth in \(x\) and \(C^1\) in \(t\). The claim is true. All later uses I found are for functions of logarithmic growth. *Text to add:* "Let \(if_t+f_{xx}=h\) with \(f,h\) continuous and of polynomial growth. Testing with \(\chi(t)\,\partial_x^jk_N(x-y)\), which is a Schwartz function of \(y\), gives \(\partial_t\partial_x^jP_{\le N}f=i\partial_x^{j+2}P_{\le N}f-i\partial_x^jP_{\le N}h\) in the sense of distributions in \(t\), and the right side is continuous."

**Finding 2 (cosmetic). Wording of the choice of \(C_\sharp\).** Section 0 defines \(\mathcal G_R\) with a number \(C_\sharp\) "for which Proposition 1 below holds"; Proposition 1 begins with "There is \(C_\sharp\) such that", about a \(\mathcal G_R\) that already contains \(C_\sharp\). There is no circle: steps (a)-(e) hold for every \(C_\sharp\ge1\), and step (f) fixes the number by conditions that contain only \(p\). *Clearer:* "Let \(\mathcal G_R\) and \(D_1\) be formed with a fixed number \(C_\sharp\ge12p/\gamma\) that depends only on \(p\)."

**Finding 3 (cosmetic). Proof of (D1), common constants for \(u_1,u_2\).** With \(\tau=\min(\tau_1,\tau_2)\) and \(t\in(T-\tau_1,T-\tau]\) the interval \([t,t+\tau_1]\) leaves \([-T,T]\). Use \([t,t+\tau]\subset[T-\tau_1,T]\) and property (i). Half a sentence is enough.

*For information.* The text claims that \(\mathcal G_R\) is subadditive in the time interval (property (ii)), which is true. Superadditivity is false without the cost of the joining jump (example in `t3`), and it is not claimed; in the proof of Theorem H' these jumps are paid for.

## 3. Line-by-line check

### 3.1 Section 1

- (V0), (V1), (V3), (V4), (V6) agree with [V3] Lemmas 0, 1, 5, 7 and the weights in Section 4 there. (V2) agrees with [V3] Lemma 2 for (G1), (G2), which holds for all \(p>1\); the text requires \(\delta\le\gamma/1000\), which is stronger than the \(\delta\le1/1000\) of [V3].
- (V2) goes back to BS Prop. 4.1 and to BS Prop. 4.2 with \((\alpha,\beta)=(\frac15,0)\) and \((0,\frac12-\delta)\). Both hold for \(p>1\), and \(2\alpha+\beta<\frac12\) in both cases.
- (V5) rederived for all \(p>1\). \(F(z)=|z|^{p-1}z\) is \(C^1\), \(a=\int_0^1\frac{p+1}2|z_s|^{p-1}ds\) is real, \(|b|\le\frac{p-1}2\max(|u_1|,|u_2|)^{p-1}\). The functions \(|z|^{p-1}\), \(|z|^{p-3}z^2\) are homogeneous of degree \(p-1\) and smooth away from 0, so they are Hoelder continuous with exponent \(\gamma=\min(1,p-1)\) and factor \((|z|+|z'|)^{p-1-\gamma}\). This gives (1.3), also for \(1<p<2\).
- BS numbers and hypotheses are right: Theorem 1.1 (\(3\le p\le5\)); Lemma 3.9; Prop. 3.12 (\(p>1\), one probability space for all \(L\), implies (0.1) for every \(\eta<1\)); Lemma 3.15; Props. 4.1, 4.2 (\(p>1\)); Prop. 5.4 with (5.15) (\(p\ge3\)).

### 3.2 Definition (0.3)

- \(R\ge4\) gives \(\Lambda>1\), so \(D_1\ge1\) exists and \(D_1>\frac12\Lambda^{C_\sharp}\). For fixed \(y\) the set \(\{|x-y|\le D_1,|x|\le R^2\}\) is compact or empty, so \(t\mapsto G_R[u](t,y)\) is continuous and \(0\le\mathcal G_R<\infty\).
- (i) Constant extension, because \(G_R\ge0\). (ii) A restricted path keeps its jumps except possibly one at \(t_2\). (iii) For each path the integrals differ by at most the stated modulus; so \(\mathcal G_R\) is continuous, hence measurable. (iv) Reversal keeps integral and cost.
- Remark on [V3]: a new piece costs at least \(\kappa_0\log(1+\frac{D_0}{2D_1})\ge\frac{\kappa_0}2\log D_0\ge4p\Gamma_0\); the hypotheses are quoted as in [V3] (0.4), (0.5). Correct.

### 3.3 The growth function

- (\(\phi\)1): a degenerate last interval is allowed in the definition of a path. (\(\phi\)2): continuation by the constant \(x\); for the upper bound the path \((\min(s_i,t),y_i)\) has the same cost and last value. (\(\phi\)3): \(B\le2p(G_R[u_1]+G_R[u_2])\), and the path on \([0,t]\) is extended to \([0,T]\) by a constant.
- (2.1): \(\phi^{(N_0)}=\phi\) by (\(\phi\)1); \(1+\frac aN\le\frac{N'}N(1+\frac a{N'})\) gives the loss \(\kappa_0\log\frac{N'}N\); the mollification costs at most \(\kappa_0\log2\).
- (2.2): \(\phi^{(N)}\) is Lipschitz in \(t\). By Fubini, for almost every \(t\) the derivative exists for almost every \(z\); by dominated convergence \(\partial_t\phi_N(t,x)\) then exists for *all* \(x\). For \(|x-z|\le N_0=D_1\), \(|x|\le R^2\) we have \(B(s,z)\ge2|b(s,x)|\). Correct.
- (2.3): the factor is \(e\le3\).

### 3.4 Proposition 1

- (2.4) is an exact identity. There is no commutator of \(P_N\) with the weight, because the weight is applied after \(Q_N\). It enters only through the flux \(2\int\partial_x\omega_N\,\mathrm{Im}(\bar w_N\partial_xw_N)\le CN^{-1}\cdot N\,s_N^2\).
- (2.5), Case 1 (\(N'\le4N\)): commutator with a kernel of width \(N^{-1}\), gain \(N^{-\gamma_1}\). Case 2 (\(N'\ge8N\)): the supports are \(|\xi|\ge\frac{23}{64}N'\) and \(|\xi|\le\frac9{64}N'\); the exponent is \(\gamma_1-\frac{\kappa_0}2\ge(0.499-0.005)\gamma>0.48\gamma\). Case 3: \(\frac{55}{64}R>\frac{36}{64}R\); \(\|w_>\|_\sigma\le CR^\delta\Lambda^{1/2}\). For \(|x|>R^2\) everything is polylogarithmic and (V6) applies. Correct.
- (2.6): all row sums are \(\le C(p)N_0^{-\gamma_2/2}\).
- (2.7), (2.8): the term with \(a\) vanishes because \(a\) is real. For \(N=N_0\) the term with \(b\bar w\) is absorbed by \(-\int\partial_t\phi_{N_0}\,\omega_{N_0}|w_{N_0}|^2\). For \(N>N_0\) only \(\partial_t\phi_N\ge0\) is used.
- (2.9), (2.10): \(|b-b_\sharp|\le C\Lambda^p(s_0^{\gamma/5}+s_0^{\gamma_1})\le C\Lambda^{-p}\). Here the Hoelder bound in time is needed. \(\partial_x^2\mathcal K=1\) on the support, and \(\mathrm{Re}(-2iz)=2\,\mathrm{Im}\,z\). Correct.
- (f) With \(C_\sharp=12p/\gamma\) the factors are \(\Lambda^{p-2.88p}\), \(\Lambda^{p-2p/\gamma}\), \(\Lambda^{p-4p/\gamma}\) and smaller ones. All are negative powers, so \(C_\sharp\) depends on \(p\) only. At \(t=0\) all weights are \(\sigma\). The final factor is \(C\Lambda^2\le\Lambda^3\).

### 3.5 Theorem C'

- \(8R_{(0)}^2\le L\) gives \(L/2\ge4R_{(k)}^2\) for all \(k\). So (0.4) and (V2) are used only where they are assumed; the case \(L<4R^2\) never occurs. By (V0) and property (iii), (0.4) applies to \(u_L(\cdot+(k-1)\tau)\).
- (2.11), \(k=1\): \(L^{-2\eta}\le R_{(1)}^{-32}\), so the right side is \(\le CR_{(1)}^{-6}\).
- (2.11), Proposition 1: the two functionals together give \(\exp(\frac\gamma4\Lambda)=R^{\gamma/4}\); the result is \(R^{-3\gamma/4+9\delta}\). (0.4) is needed for both solutions because \(|b|\) contains both \(|u_i|^{p-1}\).
- (2.11), step \(k\to k+1\), with \(R_{(k)}\ge R_{(k+1)}^2\): one needs \(-\frac{3\gamma}2+18\delta<-\gamma+8\delta\) and \(-1+4\delta<-\gamma+8\delta\). Both hold for \(0<\delta\le\gamma/1000\). The number of steps \(n=T/\tau\) does not depend on \(L\).
- (2.12): the low part is at most \(CR_{(n)}^{-\gamma/4+5\delta}\le R_{(n)}^{-\gamma/5}\); the high part is at most \(CM^{-3\delta}\Lambda_n^{1/2}\le M^{-\delta}\), since \(\alpha-\frac12+\delta\le-3\delta\).
- Time reversal, Borel-Cantelli, summation over \(2L,4L,\dots\), \(u(0)=\varphi\) and \(\mathrm{Law}(u(t))=\mu\) are correct.
- The remark for \(p\le5\) after Theorem C' is correct: \(\frac{2(p-1)}{p+3}\le1\) if and only if \(p\le5\).

### 3.6 Theorems A' and D'

- A': (0.5) with \(T=1\) gives (0.4) with \(\tau=1\), \(c_0=10\) and constants that depend on \(p\) only.
- (D1): \(\mathcal Y_p\) is invariant under translations and under \(u\mapsto\overline{u(-t,x)}\), so \(t_0\) is arbitrary. Each step gives \(P_{\le N}w=0\) for every fixed \(N\) as \(R\to\infty\); the last step starts at \(T-\tau\). See finding 3.
- "The limit is in \(\mathcal Y_p\)": the intervals \([t_j,t_j+\tau]\) cover every interval of length \(\tau/2\) in \([-T,T]\); the conditions are closed by (iii); \(\mathbb P(\limsup_L\mathcal B_{R,L})\ge\limsup_L\mathbb P(\mathcal B_{R,L})\); Borel-Cantelli over dyadic \(R\). Correct.
- (D2), (D3): \(\mathcal Y_p\) and \(\mathcal S\) are Borel sets; \(r\) is continuous and by (D1) injective; Lusin-Souslin gives that \(\Sigma\) and \(r^{-1}\) are Borel. Flow property and invariance follow. Correct.
- The remark on (Y2) (constant \(12p\); superfluous for \(p\le3\)) is correct.

### 3.7 Theorem E'

- \(\frac{2(p-1)}{p+3}=1+\frac1{\alpha_p}\). The second inequality in (7.1) is equivalent to \(\log R\le(c_2/t)^{\alpha_p}\). In (7.2), \(R^{\frac14-1+7\delta}\Lambda^3e^{C_*}\le R^{-\frac34+8\delta}\). Then \(\frac1{16}-\frac38+4\delta<-\frac14\) and \(-\frac12+\delta<-\frac25<-\frac13\).
- Order of choice: \(c_2\), then \(t_1\) and \(c\), then \(C\) (in (E1)) or \(C_1\) (in (E2)). For \(t>t_1\) both claims are trivial, as stated.
- (E2): \(C_1\) depends on \(\eta\) through \(L^\eta\ge R^2\). The probability is \(1-CR^{-2}\), and \(CR^{-2}\le C_1M^{-1}\).
- Paragraph after the theorem: the event is open, so the bound passes to limits in law; \(c'=2^{-\alpha_p}c\) is right for \(2^{-j-1}<|s|\le2^{-j}\).
- Relation to BS Prop. 5.4: correct. (5.15) is stated for \(p\ge3\), for the pair \(u_L,u_{L/2}\) and all \(t,t_0\in[-T,T]\), with the factor \(\exp(A_2\log(T+R)^{2(p-1)/(p+3)}|t-t_0|)\). For \(\log R=(c/t)^{\alpha_p}\) with small \(c\) this is a small power of \(R\). The proof there works for any two solutions with the same bounds. BS contains no statement for short times with \(R\) depending on \(t\).

## 4. Second derivation of the most critical step

I regard the multi-scale energy estimate (2.5)-(2.10) as most critical: weights that differ from scale to scale must be compatible with the exchange between frequencies. Here is another proof. It uses the weights \(\omega_N\), (2.2), (2.3), (V4), but neither the supports of products nor bounds for \(P_{>N}a\), and it applies the normal form to the function instead of to the energy.

**Coupling.** Let \(f=w_{N'}\) with \(N'\ge4N\), and let \(\tilde P=P_{\le3N'/8}\). Its symbol is 1 for \(|\xi|\le\frac38N'\), which contains the support \(|\xi|\le\frac98N\) of \(Q_N\). It is 0 for \(|\xi|\ge\frac{27}{64}N'\), so \(\tilde Pf=0\) and \(Q_Nf=0\). Hence
\[ [Q_N,a]f=Q_N(af)=Q_N\tilde P(af)=Q_N[\tilde P,a]f. \]
The commutator \([\tilde P,a]f\) is estimated as in Case 1, but at scale \(N'\): for \(|x|\le R^2\) its norm in \(L^2(\omega_N)\) is at most \(C\Lambda^pN'^{-\gamma_1}\|f\|_{\omega_N}\), and the rest contributes \(CR^{-3}\). \(Q_N\) is bounded on \(L^2(\omega_N)\) and \(L^2(\sigma)\) by (V4), and (2.3) gives \(C\Lambda^pN'^{-\gamma_1+\kappa_0/2}s_{N'}\). For \(N'\le2N\) use Case 1. For \(f=w_>\), \(N\le R/2\), take \(\tilde P=P_{\le3R/4}\) (symbol 1 for \(|\xi|\le\frac34R\), 0 for \(|\xi|\ge\frac{27}{32}R\)) in \(L^2(\sigma)\). The terms with \(b,\bar w\) are the same. This is (2.5).

**Normal form for the function.** Let \(N>N_0\), \(W_N=\mathcal K\bar w_N\), \(z_N=w_N-\frac12b_\sharp W_N\). From \((i\partial_t+\partial_x^2)\bar w_N=2\partial_x^2\bar w_N-\bar f_N\) we get \((i\partial_t+\partial_x^2)W_N=2\bar w_N-\mathcal K\bar f_N\), and therefore
\[ (i\partial_t+\partial_x^2)z_N=a z_N+h_N, \]
\[ h_N=\tfrac12ab_\sharp W_N+(b-b_\sharp)\bar w_N+g_N+\tfrac12b_\sharp\mathcal K\bar f_N-\tfrac12\big(i\partial_tb_\sharp W_N+2\partial_xb_\sharp\partial_xW_N+\partial_x^2b_\sharp W_N\big). \]
The resonant term \(b\bar w_N\) is gone. For \(C_\sharp=12p/\gamma\) the factors \(\Lambda^{2p}N^{-2}\), \(s_0^{-1}\Lambda^pN^{-1}\), \(s_0^{-2}\Lambda^pN^{-2}\) are \(\le1\), so
\[ \|h_N\|_{\omega_N}\le Cs_N+C\|g_N\|_{\omega_N}+CR^{-3},\qquad \|z_N-w_N\|_{\omega_N}\le\tfrac18s_N+CR^{-3},\qquad \|\partial_xz_N\|_{\omega_N}\le CNs_N+CR^{-3}. \]
Since \(a\) is real and \(\partial_t\phi_N\ge0\),
\[ \frac d{dt}\|z_N\|_{\omega_N}^2\le2\int\partial_x\omega_N\,\mathrm{Im}(\bar z_N\partial_xz_N)+2\,\mathrm{Im}\int\omega_N\bar z_Nh_N\le C\|z_N\|_{\omega_N}\big(s_N+\|g_N\|_{\omega_N}+R^{-3}\big). \]
Together with (2.8) and (2.6), Gronwall's inequality for \(s_{N_0}^2+\sum_{N>N_0}\|z_N\|_{\omega_N}^2+R^{-\gamma+7\delta}\) gives the same conclusion as step (f), with the same \(C_\sharp\). \(\square\)

## 5. Constants

- \(\gamma,\kappa_0,\gamma_1,\gamma_2,C_\sharp\): \(p\) only (\(\gamma_1\) also \(\delta\)). \(C_*,R_0\) in Proposition 1: \(p,\delta,A_0\), not \(T\); this is used in (E1), (E2) for intervals \([0,t]\) with \(t\to0\).
- Theorem C': \(\delta(p,\alpha)\), \(A_0(p,T,\delta)\), \(n=T/\tau\), then \(L_0\), \(\eta'\), \(C'\). No constant depends on \(L\) or \(k\).
- I found no constant that is used before it is chosen, no forbidden dependence and no unstated smallness or genericity assumption.

## 6. Tests (numerical evidence, not proof; programs in `checks/larger-p-audit-b`)

- `t1`, exact arithmetic in \(\mathbb Q(i)\), random trigonometric polynomials: (2.4), (2.7), the formula for \(dX_N/dt\), and the equation and energy identity for \(z_N\) hold exactly (42 cases). `t6`: the coupling identity of Section 4 is exact (48 cases); the covering by \([t_j,t_j+\tau]\) is confirmed with rational numbers.
- `t2`, exact rational arithmetic: all exponents of Section 2 and of the proofs of A', D', E', for 600 values of \(p\) from 1.005 to 10000 and two values of \(\delta\) each. All conditions are affine in \(\delta\).
- `t3`: \(\phi\) by dynamic programming agrees with a maximum over all paths on small examples; (i), (ii), (iv), (\(\phi\)1)-(\(\phi\)3), (2.1), (2.2) hold.
- `t4`: numerical solutions of (NLS), \(p=1.2,1.5,3,5.5,6,7\). The residuals of (2.4), (2.7) and \(dX_N/dt\) are between \(7\cdot10^{-5}\) and \(10^{-2}\) and they are the error of the difference quotient: for \(p=1.2,1.5,6\) I halved the time step twice, and they fell by a factor 4 each time. The absorbed term in (2.8) is at most 0.25 times the gain.
- `t5`: (2.5) for coefficients that are exactly Hoelder-\(\frac12\), \(N,N'\) from 4 to 1024, weights with the full logarithmic modulus: the quotient times \(\max(N,N')^{0.48}\) stays below 1.5. For the transfer from high to low frequency the gain \(N'^{-1/2}\) is attained, so the estimate is sharp there.
- The author's three programs (`check_exponents.py`, `check_identities.py` and `lemma6_check.py` in the folder `checks`) run and give what the text says; nothing here rests on them.

## 7. Attempts to break the statements

- Constant \(b=\beta>0\), \(a=0\): \(w=e^{-i\pi/4}e^{\beta t}\) solves \(iw_t+w_{xx}=\beta\bar w\), and \(|w|^2=e^{2\beta t}=\exp\int B\). So the factor 2 in \(B\) is necessary, and the text has it.
- Plane waves \(Ae^{-iA^{p-1}t}\), \(Be^{-iB^{p-1}t}\): \(|w(t)|^2\le(A-B)^2+AB(A^{p-1}-B^{p-1})^2t^2\), far below the bound.
- Powers close to 1 and zeros of \(u_i\), where \(|u|^{p-1}\) is only Hoelder continuous (t4), and peaks of \(b\) that jump (t3): no contradiction.

## 8. Limits of this audit

- Theorem B' is assumed. Theorems F', H', I' and Corollary G' were read but not checked.
- The results of BS and the lemmas of [V3] are used as quoted. I read the proofs of [V3] Lemmas 0, 1, 2, 5, 7; I checked only those of Lemmas 5 and 7 and the part of Lemma 2 on (G1), (G2) in detail.
