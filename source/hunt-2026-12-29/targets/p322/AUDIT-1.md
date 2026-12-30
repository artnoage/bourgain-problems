*Written by an independent AI agent (Grok Bot using Grok Build) about `NOTE.md` in this folder, mainly about Theorem 1 (P322). Line numbers refer to the audited file with the sha256 given below. Its findings are carried out in the paper. No human has checked the proof or this report.*

# Audit A of `UNCONDITIONAL-v1.md`: the two-eigenvalue estimate for all intervals

Auditor `p322-audit-a`, 30 December 2026. Written by an AI model (Claude Opus). No human has checked this report.

**Object.** `NOTE.md` in this folder, sha256 `9d8315e214e4b19fb00f9e39d44d59319f6c2068dfa7410c16c927de1fb9eb3f`, 39,922 bytes. The hash was checked at the start and again at the end.

**What I did.** Sections 0 to 5 (my part): three readings, line by line, every step derived again. Sections 6 and 7: one complete reading with every step derived again, and a second look at Lemmas 9 and 10. Sections 8 to 11: read, every remark checked. The theorem (T) of P183 is taken as given.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| (T) quoted correctly, nothing more of P183 used in the proofs | yes |
| Section 1: (1.1) to (1.4), Lemma 1 | VALID |
| (2.1), Lemma 2, Lemma 3, Lemma 4 | VALID |
| (3.1), Lemma 5 (a), (b) | VALID |
| Lemma 6, Corollary 7 | VALID |
| Lemma 8, product estimate (5.1) | VALID |
| **Theorem 1**, (0.1) and (0.2) | **VALID** |
| 0.3, "Bourgain's form" (1.14) for all intervals | VALID WITH MINOR FIXES (one line, F1) |
| **P322, given (T)** | **VALID** |
| Lemma 9, Theorem 2(a) (auditor B is responsible) | VALID |
| Lemma 10, Theorem 2(b) (auditor B is responsible) | VALID |
| Remarks 1 to 3 and 5 to 7 | correct |
| Remark 4 (not used in the proofs) | VALID WITH MINOR FIXES (F6) |

I found no mathematical error and no missing step in the proof of Theorem 1. All findings (Section 5) concern wording. Three steps are confirmed by a second proof (Section 6): Lemma 6, Corollary 7, and the intervals at the edges of the spectrum.

## 2. The input (T)

I compared Section 0.2 with `../p183/NOTE-1-MAIN-PROOF.md` (sha256 `257282131a63…`) and `../p183/NOTE-2-WINDOW-GAP.md` (sha256 `fd6b52a6a24f…`).

- (T1) is Theorem 1 there: \(\|f_E\|_{L^2}\le|\lambda|^{-2400}\), \(\|f_E\|_{L^4}\le|\lambda|^{-4800}\) for \(|E|\le2+|\lambda|\), density with respect to the angle on \(\mathbb R/\pi\mathbb Z\). Uniqueness is Lemma 1.1(c) there.
- (T2) is Theorem 2 there: Lipschitz constant \(|\lambda|^{-4800}\) on \(\mathbb R\).
- (T3) is Theorem 3 there, with the same formula and \(F_E(t)=f_E(\arctan t)/(1+t^2)\), and \(N'=0\) for \(|E|\ge2+|\lambda|\).
- The matrices, the fair signs and the model are the same. \(\lambda_0\) is absolute, and \(\lambda_0\le\frac14\) loses nothing (see F7).
- The definition of \(N\) differs in form only (F2).
- The proof of Theorem 1 uses only (T1) and (T2). (T3) enters only in Theorem 2. Remarks 1 and 2 also use Lemma 1.1(b) and Propositions 2.1, 2.2 of P183; these are quoted correctly, and nothing depends on them.

## 3. Line-by-line check, Sections 1 to 5

**Section 1.** (1.1), (1.2) correct; \(\|A_{v,E}\|^2\le6.25+2=8.25<9\). \(\theta_j\) is strictly decreasing for \(j\ge1\). \(\varphi_j\) is nondecreasing, and strictly increasing for \(j\le n-1\), because \(\cos\varphi_{n-1}\ne0\). (1.3) holds also when \(\theta_n/\pi-\frac12\) is an integer. Reflection: \(JA_{v,E}J=A_{v,E}^{-1}\) with \(J=\begin{pmatrix}0&1\\1&0\end{pmatrix}\); the two lifts agree at one point; \(\Delta_j^+\) equals the left gap at step \(n-j\) of the reversed potential, so it depends on \(v_{j+1},\dots,v_n\) only and has the law of \(\Delta_{n-j}\). (1.4) and Lemma 1 are correct, also for \(j=0\) and \(j=n\).

**Section 2.** \(\kappa(mt)\le m\kappa(t)\), \(\kappa(t)\ge t/5\), and the identity for \(\sigma_E\) are correct. Lemma 2: the error is at most \(\frac32\); the proof also shows that the limit \(N(E)\) exists.

*Lemma 3.* [BDF, Theorem 2.3] holds for every real \(E\). [BDF, Proposition 3.2] is stated for \(E\in[-\kappa,\kappa]\), \(\kappa=2+\max|\operatorname{supp}|\), a closed interval, so the edges are included, and it is uniform in the unit vector. It is not uniform in \(E\); the text supplies this correctly by continuity, superadditivity and compactness. The Taylor bound, the formula \(d(Mx,My)=d(x,y)/(|Me_x||Me_y|)\) and the Cauchy–Schwarz step are correct.

*Lemma 4.* The two orbits run at the energy \(b\). The drift of \(h_b\) is exact. The drift of \(h_a\) has per step an error in \([0,\kappa(\delta)]\) for each orbit, so at most \(\kappa(\delta)\) for the difference. \(|\sin u|\le\frac\delta2\) with \(u\in[0,\pi]\) gives \(u\le0.79\delta\) or \(\pi-u\le0.79\delta\). The choice of \(k\) is possible because \(\delta\le\frac12\). Correct.

**Section 3.** The drift in (3.1) is exactly \(\Delta N\), and \(|W_j-m_j|=|h_a(\theta_j(b))-h_b(\theta_j(b))|\le\omega(\delta)\). Lemma 5(a): the stopping time is bounded by \(n\) and \(m_\tau\ge0\). Lemma 5(b): \(m_j\ge r\) for \(j\ge T_r\) because the maps commute with the shift by \(\pi\) and (1.2) has the right sign; the gap at time \(T_r\) is less than \(r\pi+\delta\); the case \(r=0\) is included; optional stopping between \(T_r\) and \(\min(T_{r+1},n)\) is correct.

**Section 4, Lemma 6** (the point I tried hardest to break).
- *Poles and signs.* \(\cot\theta_j\) is a real rational function that maps \(\mathbb C_+\) to itself, and the Möbius map from \(\cot\theta_j\) to \(G\) has determinant \(\cos^2A+\sin^2A=1\). So all poles are real and simple, with \(\gamma_i>0\), \(\alpha\ge0\).
- *Branch.* On \([a',b')\) one has \(0<\theta_j(E)-A<\pi\) by strict monotonicity and the hypothesis, so \(G\) is finite there. At \(b'\) there is always a pole; the case \(p_i=b'\) is allowed in the estimate for \(p_i\ge b'\), where it gives equality.
- *Increments.* For \(p_i\ge b'\) and for \(p_i<a'\) both increments are positive, with quotient \(\frac{b-a}{a-a'}\cdot\frac{p_i-a'}{p_i-b}\). Both bounds are correct. The last step uses \(0<B<C<D<\pi\), which is strict.

**Corollary 7.** The case \(\Delta'\ge\pi\) (the enlarged interval already has a gap \(\ge\pi\)) is trivial and is treated first. Otherwise Lemma 6 is applied to \(a'<a<b_0<b'\) with \(b'-b_0\ge C_1\delta\). \(\frac{2C_1+1}{C_1^2}\le\frac3{C_1}\), \(3/0.247<12.2\), \(\frac{12.2}{80}=0.1525<\sin\frac14=0.2474\), \(\frac\pi2\cdot12.2<20\). Correct.

**Section 5, Lemma 8.** Interlacing, removal of the site \(\tau\) (also for \(\tau=1\), \(\tau=n\), \(n=1\)), independence, \(u_{n+1+l}\ge u_n+u_l\) and the limit are correct.

**(5.1).** \(\tau\ge1\) as \(\Delta_0=0\), and \(\tau\le n\) as \(\Delta_n\ge\pi\). \(\Delta_\tau\le9\Delta_{\tau-1}+\delta<2.75<\pi-\frac14\), so \(\Delta_\tau^+\ge\pi-\Delta_\tau>\frac14\). \(\{\tau=j\}\) depends on \(v_1,\dots,v_j\) and \(\Delta_j^+\) on \(v_{j+1},\dots,v_n\), so the probabilities multiply for each fixed \(j\). The term \(j=n\) is \(0\) because \(\Delta_0=0\). Correct.

**From the gap for \(I\) to the mass for \(I'\).** \(\Delta_j\ge\frac14\) forces \(j\ge1\), so Corollary 7 applies. If the path for \(I'\) has length \(\ge\pi\), then \(m'_j\ge1\). Otherwise its complement is an arc of length \(\le20/C_1\) and \(m'_j\ge1-\kappa(20/C_1)\ge\frac12\). This needs \(a'\in K_*\), which holds in Case 3. Lemma 5(a) is applied to \([a',b']\subset K_*\) with \(\delta'\le\frac12\), as required. \(C_1\) depends on \(\lambda\) only. Correct.

**The three cases.** Case 1 is trivial with \(C\ge4(2C_1+1)^2\). Case 2: \(I\subset[a,\infty)\), \(1-N(a)=N(E_*)-N(a)\le D(C_1+1)\delta\), \(n+1\le2n\); the reflection \(u_j\mapsto(-1)^ju_j\) is correct. Case 3: as above. The cases are exhaustive. (0.2) follows for every \(\beta<\frac12\).

## 4. Sections 6 to 8

**Lemma 9.** \(\mathcal S\) is a closed semigroup and contains the inverses of its elliptic elements. \(U=A'A^{-1}\), \(Y=A^{-1}A'\), \(\operatorname{tr}UY=2-t^2\), the recursion for \((a_i,c_i)\), \(|c_i|=|t|^{2^{i+1}-1}\), the use of Cartan's theorem and the kernels of \(\operatorname{ad}E_{12}\), \(\operatorname{ad}E_{21}\) are correct. The case in which only one letter is elliptic is covered. **Theorem 2(a)** follows from (T3).

**Lemma 10.** (g1): \((\frac\pi2+\frac14)\epsilon\le2\epsilon\). (g2): the arc has length at most \((10+\pi)\epsilon<13.2\epsilon\le14\epsilon\). (i): \(r_E=-h_E\) on \((-\frac\pi2,\frac\pi2]\), and the discontinuities of \(r_a\) are at distance \(>5\epsilon\). (ii): the lattices for the three counting functions are right, \(\varphi_c(a)\) is independent of \(v_1,\dots,v_c\), and the increments \(k_1\pi\), \(k_2\pi\), \((k_1+k_2)\pi\) up to \(4\epsilon\) determine the numbers. Correct.

**Theorem 2(b).** The order of limits (\(n\to\infty\), then \(m\to\infty\)), the bound for \(\mathbb E[Y_i;Y_i\ge2]\) from Theorem 1 and Lemma 5(b), the estimate of the characteristic functions, and the case \(|E_0|\ge2+|\lambda|\) (Lemma 8 and \(N'(E_0)=0\)) are correct.

**Section 8.** Remark 1: \(\kappa(20/C_1)\le|\lambda|^{-2400}(20/C_1)^{1/2}=\frac12\) for \(C_1=80|\lambda|^{-4800}\). Remarks 2, 3, 5 and 6 are correct. Remark 7: I read `EDGE-NOTE.md` once and found it correct. Remark 4: see F6.

## 5. Findings, with corrected text

None of them affects the validity of Theorem 1 or Theorem 2.

**F1 (0.3, "Bourgain's form"; editorial, but needed for the words "all intervals").** (1.14) is stated in [B1] without a restriction on \(|I|\), Theorem 1 only for \(|I|<\frac12\). Add at the end of the paragraph:
> For \(|I|\ge\frac12\) the bound (1.14) is trivial if \(C\ge4\), because its first term is at least \(C/4\). An interval with \(|I|=0\) contains at most one eigenvalue, because all eigenvalues are simple. So (1.14) holds for every interval \(I\subset\mathbb R\).

**F2 (0.1 and 0.2; editorial).** P183 defines \(N\) differently. Add to 0.2:
> In [P183] \(N(E)=\mathbb E\langle\delta_0,1_{(-\infty,E]}(H)\delta_0\rangle\). This is the same function, because \(\frac1n\mathbb E\,dX_n\to dN\) weakly and \(N\) is continuous [P183, core-b, Section 6.1].

**F3 (0.3, parenthesis on [B1]; editorial).** [B1, Section 5] says only "independent \(\{0,1\}\)-valued" and gives no probabilities. Write:
> (In [B1, Section 5] the potential is \(\lambda_Bv_n\) with independent \(v_n\in\{0,1\}\); the probabilities are not stated there, and they are \(\frac12,\frac12\) in [B2, (1.1)]. With fair probabilities this is the present model with \(\lambda=\lambda_B/2\), after a shift of the energy by \(\lambda_B/2\).)

**F4 (Section 5, Case 3; editorial).** \(\tau\) is introduced only on \(\{X_n(I)\ge2\}\), but (5.1) uses \(\mathbb P(\tau=j)\) on the whole space. Write:
> For every potential let \(\tau\) be the least \(j\in\{1,\dots,n\}\) with \(\Delta_j\ge\frac14\), and \(\tau=\infty\) if there is none. Now let \(X_n(I)\ge2\). By Lemma 1(ii) \(\Delta_n\ge\pi\), so \(\tau\le n\).

**F5 (Section 5, Lemma 8; editorial).** After "\(X_{[1,\tau-1]}+X_{[\tau+1,n]}\ge1\)" add:
> and \(X_{[1,\tau-1]}=0\) by the choice of \(\tau\)

**F6 (Section 8, Remark 4; minor, a condition is missing in the sketch).** For a general site law the threshold \(\frac14\) must be changed, because the constant 9 in (1.4) changes. Add:
> Let \(L_K=\sup\{\|A_{v,E}\|^2:v\in\operatorname{supp}\mu,\ E\in K\}\). The threshold \(\frac14\) is replaced by a number \(g\in(0,\frac12]\), and \(\delta_0\) is chosen, such that \((L_K+1)g+\delta_0\le\pi\). Then \(\Delta_\tau\le\pi-g\) and \(\Delta_\tau^+\ge g\). \(C_1\) depends on \(g\) and is so large that Corollary 7 holds with \(g\) in place of \(\frac14\) and the remaining arc has \(\nu_E\)-mass at most \(\frac12\) for all \(E\in K\). This is possible because \(\nu_E\) is unique, has no atoms and depends weakly continuously on \(E\).

With this addition I checked the remark: it is correct.

**F7 (Section 9, optional).** "For \(\lambda_0<|\lambda|\le\frac14\) nothing is claimed" can be sharpened: (0.1) is false, whatever the constant, for every \(|\lambda|>\frac12(2^{2/3}+2^{-2/3})-1=0.1086\dots\); proof in 6.4. This does not contradict (T), whose \(\lambda_0\) is absolute and very small. It shows that Theorem 1 with the exponent \(\frac34\) is consistent with (T1) and that smallness of \(\lambda\) is necessary.

**F8 (optional).** 0.2 or 0.3 could say that Theorem 1 uses only (T1) and (T2). In Remark 5 the distinction "near \(2+|\lambda|\) if \(|\lambda|<2\), near \(|\lambda|\) otherwise" is unnecessary: energies slightly below \(2+|\lambda|\) work for every \(|\lambda|>\frac14\).

*Note.* After my third reading I saw `an internal list of changes of the author` (last reading by the author). Its items 1, 2, 4 and 5 agree with F6, F5, F2 and F7.

## 6. Independent proofs

### 6.1 Lemma 6 as a cross-ratio inequality

Let the gap over \([a',b']\) be less than \(\pi\). Choose \(A_0\) such that \(G=\cot(\theta_j-A_0)\) is finite on \([a',b']\). Then \(G(z)=\alpha z+\beta+\sum_i\frac{\gamma_i}{p_i-z}\) with \(\alpha\ge0\), \(\gamma_i>0\), \(p_i\notin[a',b']\). Let \(G[x,y]=\frac{G(x)-G(y)}{x-y}=\alpha+\sum_i\frac{\gamma_i}{(p_i-x)(p_i-y)}\) and \(\Pi(p)=(p-a')(p-a)(p-b)(p-b')\), which is positive at all \(p_i\). By the Cauchy–Binet formula
\[ G[a',a]\,G[b,b']-G[a',b']\,G[b,a]=(b-a')(b'-a)\Big\{\sum_{i<k}\frac{\gamma_i\gamma_k(p_i-p_k)^2}{\Pi(p_i)\Pi(p_k)}+\alpha\sum_i\frac{\gamma_i}{\Pi(p_i)}\Big\}\ge0 . \]
Insert \(\cot x-\cot y=\frac{\sin(y-x)}{\sin x\sin y}\); the denominators cancel. With \(Q=\frac{(b-a)(b'-a')}{(a-a')(b'-b)}\) this is
\[ \sin(\theta_j(a)-\theta_j(b))\,\sin(\theta_j(a')-\theta_j(b'))\le Q\,\sin(\theta_j(a')-\theta_j(a))\,\sin(\theta_j(b)-\theta_j(b')), \]
the last display in the proof of Lemma 6, with the same \(Q\), and with equality for \(j=1\). In words: the cross-ratio of the four directions is at most the cross-ratio of the four energies. \(\square\)

### 6.2 Corollary 7 by a Harnack argument, without Lemma 6

*Let \(0<c_0,c_1\le1\), \(r_0=4\pi/c_0\), \(L=r_0+2r_0/c_1\), \(j\ge1\). If \(\theta_j(a)-\theta_j(b)\ge c_0\), \(\delta=b-a\), then the gap over \([a-L\delta,b+L\delta]\) is at least \(\pi-c_1\).*

*Proof.* \(q=u_{j+1}+iu_j\) is a monic polynomial of degree \(j\) in \(E\). Its zeros are \(\zeta_k=x_k-iy_k\) with \(y_k>0\), because \(u_{j+1}/u_j=\cot\theta_j\) is real on \(\mathbb R\), maps \(\mathbb C_+\) to itself, and so is never \(-i\) there. By continuity from \(E=+\infty\), \(\theta_j(E)=\sum_k\arg(E-\zeta_k)\) with arguments in \((0,\pi)\), and \(-\theta_j'(E)=\sum_ky_k/|E-\zeta_k|^2\). So the gap over an interval is the sum of the angles under which it is seen from the \(\zeta_k\). Let \(m\) be the midpoint of \([a,b]\).

*Case A: \(|\zeta_k-m|\le r_0\delta\) for one \(k\).* Each of the two half-lines outside the enlarged interval is seen from \(\zeta_k\) under an angle \(\le\frac{r_0\delta}{(L+\frac12-r_0)\delta}\le\frac{c_1}2\). So the enlarged interval is seen under an angle \(\ge\pi-c_1\).

*Case B: \(|\zeta_k-m|>r_0\delta\) for all \(k\).* Let \(P=\sum_ky_k/|m-\zeta_k|^2\). On \([a,b]\), \(|E-\zeta_k|\ge\frac34|m-\zeta_k|\), so \(c_0\le\frac{16}9\delta P\). For \(|E-m|\le\frac12r_0\delta\), \(|E-\zeta_k|\le\frac32|m-\zeta_k|\), so \(-\theta_j'(E)\ge\frac49P\ge\frac{c_0}{4\delta}\). This interval has length \(r_0\delta\) and lies in the enlarged one, so the gap is at least \(\frac{r_0c_0}4=\pi\). \(\square\)

With \(c_0=\frac14\) and \(c_1\) so small that \(\kappa(c_1)\le\frac12\), this replaces Corollary 7 in the proof of Theorem 1. Only the constant factor of the enlargement is different.

### 6.3 Case 2 (edges) without Lemma 8

The proof of Case 3 also works if \([a',b']\) extends beyond \(K_*\). Lemma 4 must then be replaced by a comparison that uses (T1) only at the energy inside \(K_*\).

*Setting.* The proof of Lemma 3 covers \(K_*\) by finitely many sets that are open in \(\mathbb R\). So Lemma 3 holds on \(\widetilde K=[-E_*-\eta,E_*+\eta]\) for some \(\eta\in(0,\frac1{10}]\), and \(F_{v,E}\) is still Lipschitz with constant 9 there (\(2.6^2+2<9\)). For \(E\in\widetilde K\setminus K_*\) let \(\nu_E\) be a stationary measure. It has no atoms, since the atoms of maximal mass would form a finite set that is invariant under both letters, which [BDF, Theorem 2.3] excludes. So \(h_E\) and Lemma 2 are available at \(E\).

**Claim.** \(|h_E(x)-h_e(x)|\le C\kappa(\delta)\log\frac1\delta\) for all \(x\in\mathbb R\), \(e\in K_*\), \(E\in\widetilde K\), \(|E-e|\le\delta\le\frac12\), with \(\kappa\) from Section 2.

*Proof.* Let \(0<x<\pi\), let \(x_i,y_i\) be the orbits of \(x\) and \(0\) under \(F_{v_i,E}\), and \(u_i=x_i-y_i\in(0,\pi)\).
(a) \(u_{i+1}\le9u_i\) and \(\pi-u_{i+1}\le9(\pi-u_i)\). With \(\varepsilon_0=\frac\pi{11}\): if \(|\sin u_i|<\sin\varepsilon_0\) for all \(i\ge k\), then \(u_i\) stays near \(0\), or stays near \(\pi\), for all \(i\ge k\).
(b) The proof of Lemma 3 gives \(\mathbb E[|\sin u_{k+l}|^s\mid v_1,\dots,v_k]\le Ce^{-cl}|\sin u_k|^s\).
(c) By (a), (b) and Borel–Cantelli \(u_i\to0\) or \(u_i\to\pi\) almost surely. By Lemma 2 at \(E\), \(h_E(x)=\mathbb E[h_E(x_k)-h_E(y_k)]\) for every \(k\), and \(h_E\) is continuous. So \(h_E(x)=\mathbb P(u_i\to\pi)\).
(d) Let \(k=\lceil C'\log\frac1\delta\rceil\) and \(G=\{|\sin u_k|\le\delta^{2/s}\}\). If \(C'\) is large, then \(\mathbb P(G^c)\le C\delta^{-2}e^{-ck}\le\delta\). On \(G\), \(u_k\in[0,\delta]\cup[\pi-\delta,\pi]\), and by (a), (b) and Markov's inequality \(u\) changes sides after time \(k\) with conditional probability at most \(C\delta^2\). So \(|h_E(x)-\mathbb P(G,\,u_k\ge\pi-\delta)|\le\delta+C\delta^2\).
(e) By Lemma 2 at \(e\) and (1.2), \(\mathbb E h_e(x_i)\) and \(\mathbb E h_e(y_i)\) change in each step by \(1-N(e)\) plus an error of fixed sign and modulus \(\le\kappa(\delta)\). So \(|\mathbb E[h_e(x_k)-h_e(y_k)]-h_e(x)|\le k\kappa(\delta)\), and on \(G\) the difference \(h_e(x_k)-h_e(y_k)\) is within \(\kappa(\delta)\) of the indicator of \(u_k\ge\pi-\delta\). So \(|h_e(x)-\mathbb P(G,\,u_k\ge\pi-\delta)|\le(k+1)\kappa(\delta)+\delta\). As \(\delta\le5\kappa(\delta)\), the claim follows. \(\square\)

*Case 2.* Let \(b'>E_*\); the other edge follows by symmetry. If \(a>E_*\), then \(X_n(I)=0\). If \(\delta'>\eta\), (0.1) is trivial. Otherwise \(a'\in K_*\) and \(b'\in\widetilde K\). Now the proof of Case 3 applies. (1.4) needs the constant 9 only at the energy \(a\in K_*\). Corollary 7 has no condition on the energies. \(\kappa(20/C_1)\le\frac12\) is used for \(\nu_{a'}\) with \(a'\in K_*\). The process \(h_{a'}(\theta_j(a'))-h_{b'}(\theta_j(b'))\) has the drift \(N(b')-N(a')\le D\delta'\), and it differs from \(m'_j\) by at most \(\sup|h_{a'}-h_{b'}|\le C\kappa(\delta')\log\frac1{\delta'}\) by the claim. \(\square\)

Sections 6.2 and 6.3 together with (5.1) give a second complete proof of Theorem 1. I had the plan of this proof (thresholds for the gaps, Harnack inequality, reference energy inside the spectrum) before I saw the new file; the claim in 6.3 was written out in full only now.

### 6.4 A consistency test: (0.1) forces \(|\lambda|\le0.1087\)

*Let \(\lambda>0\), \(0<\beta<1\), and suppose that \(\mathbb P(X_n(I)\ge2)\le Cn^2\big(|I|^2+\log^2(n+\frac1{|I|})|I|^{1+\beta}\big)\) for all \(n\) and all \(I\) with \(0<|I|<\frac12\). Let \(r>1\), \(r+\frac1r=2+2\lambda\). Then \(r^{1+\beta}\le2\).*

*Proof.* Take \(L\) so large that \(r_L+\frac1{r_L}=2\lambda+2\cos\frac\pi{L+1}\) has a solution \(r_L>1\). Let \(n=2L+B\) and consider the one potential with \(+\lambda\) on the first \(L\) and the last \(L\) sites and \(-\lambda\) on the \(B\) sites between. Let \(E_1>E_2\) be its two largest eigenvalues. Both outer blocks have the top eigenvalue \(\mu_L=\lambda+2\cos\frac\pi{L+1}\) and they do not touch, so \(E_2\ge\mu_L\) by the min-max principle. Let \(u>0\) be the normalized eigenvector for \(E_1\); it is symmetric about the centre \(c\). Let \(\chi=1\) to the left of \(c\), \(-1\) to the right, \(0\) at \(c\). Then \(\chi u\perp u\) and \(\langle\chi u,(E_1-H)\chi u\rangle=\sum_ju_ju_{j+1}(\chi_j-\chi_{j+1})^2\). So \(E_1-E_2\le C\max_{|j-c|\le1}u_j^2\) for large \(B\). Between the outer blocks \(u_j\) is a multiple of \(\rho^{j-c}+\rho^{c-j}\) with \(\rho+\frac1\rho=E_1+\lambda\), so \(\rho\ge r_L\), and \(u\le1\). Hence \(E_1-E_2\le C_\lambda r_L^{-B}=:\delta\). For an interval \(I\) of length \(\delta\) that contains both eigenvalues, \(2^{-(2L+B)}\le\mathbb P(X_n(I)\ge2)\le C'B^4r_L^{-(1+\beta)B}\). Let \(B\to\infty\): \(r_L^{1+\beta}\le2\). Let \(L\to\infty\). \(\square\)

For \(\beta=\frac12\) this gives \(|\lambda|\le\frac12(2^{2/3}+2^{-2/3})-1=0.1086\dots\), the same value that an \(L^4\) density at \(E=2+|\lambda|\) requires. For \(\beta\to0\) it gives \(|\lambda|\le\frac14\), in agreement with Remark 5.

## 7. Are Bourgain's questions answered as they are stated?

**The two-eigenvalue estimate: yes, given (T).** [B1, Section 5] (arXiv:1308.4905v1): "One could actually conjecture that the analogue of Proposition 4 holds for the A-B model in 1D, at small disorder." Proposition 4 there is (1.14), \(C|\Omega|^2|I|^2+C|\Omega|\log^2(|\Omega|+\frac1{|I|})|I|^{1+\beta}\), for a box \(\Omega\) and an interval \(I\), with no restriction on \(I\) or on the energies.
- *Boxes and energies:* all, as in the question, including both edges of the spectrum.
- *Length of \(I\):* all lengths, after the line in F1. (The assumption \(\log\frac1{|I|}<cN\) in [B1] occurs only in the proof there.)
- *Exponent:* in Proposition 4, \(\beta\) is the Hölder exponent of the site law. A two-valued law has none, so the analogue must mean "with some \(\beta>0\)". Theorem 1 gives \(\beta=\frac12\) and no factor \(|\Omega|\) in the second term.
- *Coupling:* "small disorder" is \(0<|\lambda|\le\lambda_0\), with an absolute \(\lambda_0\) that is not explicit. Smallness is necessary (Remark 5, and 6.4).
- *Model:* values \(\{0,1\}\) against \(\pm1\), see F3. Unequal probabilities are not covered; [B1] does not mention them, and [B2] has fair signs.

For \(0<|\lambda|\le\lambda_0\) Theorem 1 also implies Bourgain's own result for special algebraic couplings [B2, Proposition 5, (4.14)], \(CN^2\delta^2+C\delta\log(N+\frac1\delta)\), which is restricted to \([-2+\delta_0,2-\delta_0]\) and to \(\log\frac1\delta<c\sqrt N\).

**Poisson statistics: yes, given (T).** [B2, after Proposition 2] (arXiv:1308.4562v1): "Again one could conjecture the above statement to hold under the sole assumption that \(\lambda\) be sufficiently small." The statement concerns the points \(N(E-E_0)\) with \(E\in[E_0,E_0+\frac LN]\), first \(N\to\infty\), then \(L\to\infty\), and energies in \([-2+\delta_0,2-\delta_0]\). Theorem 2(b) is this statement, with intensity \(N'(E_0)\), for every real \(E_0\), and with a \(\lambda_0\) that does not depend on \(\delta_0\). By Theorem 2(a) the limit is not degenerate for \(|E_0|<2+|\lambda|\).

## 8. Sources read at the places cited

All quotations in the file match the sources: [P183] core-b and edges; [B1] v1, Proposition 4 and Section 5; [B2] v1, (1.1), Propositions 2 and 5, Lemma 3; [BDF] arXiv:1706.06135v2, Theorem 2.3, Proposition 3.2; [Han] arXiv:2610.21268v2, Theorem 1.1, Lemma 2.3, Definition 2.2, Section 3; [DGK] arXiv:2512.00195v1, Theorem 2.4, Corollary 2.5; [RKFS] arXiv:1102.2109v1, Theorem 1; [Kl] arXiv:1101.0900v4, Theorem 2.1, and [Sh] arXiv:1311.6036v1, Theorem 3.1 (in both, \(I\) is enlarged by the fourth power of the length of the box); [HN] arXiv:2508.21215v1, Appendix D, Lemma D.1 (a power is lost in the probability). So the sentence in Section 10 on the known principle is fair.

## 9. Numerical tests (evidence only, not proof)

Own code, in `checks/audit1-*`.

- **Lemma 6** (`n1`): 4,436,008 admissible random cases (\(j<60\), \(|\lambda|\) from 0.05 to 3, energies inside, outside and near the edges). Largest quotient of the two sides 0.84; 0.925 after hill climbing. The sharper inequality of 6.1 was checked with 60 digits. **Corollary 7** with gap exactly \(\frac14\): 720,000 cases for \(C_1=80,200,1000\), no violation.
- **Exact enumeration** of all potentials (`n2`; \(n=18\), and \(n=20\) for short intervals): (1.3), (1.4), Lemma 1, \(1\le\tau\le n\), \(\Delta_\tau<2.75\), \(\Delta_\tau^+\ge\frac14\), the law of the right gap, (5.1) and Lemma 8, in the bulk, at the edges and across them. No violation. Example \(\lambda=0.25\), \(I=[2.05,2.25]\): \(0.0294\le0.1647\le0.4975\) in (5.1).
- **Lemmas 2, 4, 5, 10** (`n3`): drift equal to \(N(b)-N(a)\) up to \(2.2\cdot10^{-6}\); \(\omega(\delta)/(\kappa(\delta)\log\frac1\delta)\) between 0.09 and 0.21, also at the edges; Lemma 5(a), (b) without violation; both errors in Lemma 10 decrease as they should.
- **Attack on (0.1) by single potentials** (`n4`): double wells with \(n\) up to 200, 80 digits. For \(\lambda\le0.108\) the quotient of \(2^{-n}\) and the bracket squared in (0.1) decreases with the length of the barrier. For \(\lambda=0.2\) and \(0.25\) it grows (up to \(2.65\cdot10^6\)), as 6.4 predicts.
- **Attack on (0.1) by all intervals** (`n5`): all potentials, \(n\le19\), \(\lambda=0.05,0.1,0.2,0.25\), all positions of \(I\) and 18 lengths from \(10^{-9}\) to 0.32. Largest quotient of the two sides of (0.1) without \(C\): 0.115.
- **The chain in Case 3** with the constants of the text (`n6`; \(\lambda=0.1\), \(n\) up to 3000, 40,000 to 60,000 samples, five intervals of length \(10^{-6}\) or \(10^{-5}\)): the inclusion \(\{\Delta_j\ge\frac14\}\subset\{m'_j\ge\frac12\}\) is never violated.
- **6.3** (`n7`, `n7b`): the claim at and beyond the edge, quotient at most 0.66, decreasing with \(\delta\); \(h_E(x)=\mathbb P(u_i\to\pi)\) within the sampling error (the first run at \(E=1\) had too few steps to decide and was repeated with 15,000 steps in `n7b`); the chain for three intervals at or across the edge, no violation.

## 10. Not checked

The proof of (T). Whether the results are new (I checked the citations but made no search of the literature). The scripts of the author named in Section 11. Theorem 2 was read less often than Theorem 1.
