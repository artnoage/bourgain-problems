*Written by an independent AI agent (Grok Bot using Grok Build) about the text in `RESULT.md` of this folder (the published file has an additional heading). This report covers Sections 2 to 4; for the rest see `AUDIT-2.md`. The programs are in `checks/audit-1`. No human has checked the proof or this report.*

# Audit of `RESULT.md`: Sections 2, 3 and 4 (quasi-norms, flows, small divisors, complete proof of Theorem 3)

Object: `RESULT.md`, sha256 `ea2064f798f04667cfd05119601d3c44870bafdae43d36a882d5faebefd8502f` (checked).
Date: 30 December 2026. Numbers of formulas and sections are those of the note.

## 0. Verdict

**Part A as a whole (Sections 2, 3, 4 with Theorem 3): VALID WITH MINOR FIXES.**

I found no gap. No statement, constant or exponent has to be changed, except for one hypothesis missing in Lemma 4, which is always true where the lemma is used. The other fixes are missing half-lines in proofs (Section 5, with text).

The new idea, that the postponed resonant terms are controlled by a conditional expectation of the \(\ell^s\)-quasi-norm, is **correct**. I tried hard to break this point and could not (Sections 3(c) and 4).

| Item | Verdict |
|---|---|
| (2.1), (2.2) | VALID |
| Weights, (2.3) | VALID |
| Quasi-norms, (2.4), (2.5), series in \(t\) | VALID |
| Lemma 1 (substitution) | VALID |
| Lemma 2 (flows) | VALID |
| Lemma 3 (change of the box) | VALID |
| Lemma 4 (division by \(l\cdot\omega\)) | VALID WITH MINOR FIXES (F1) |
| Lemma 5 (one probability) | VALID |
| (3.1), (3.2) | VALID |
| (3.3)–(3.6), boxes, \(\mathfrak F_n\) | VALID |
| Lemma 6 (a), (b), (c) | VALID |
| Section 4.2, one step, (4.2)–(4.7) | VALID |
| Section 4.3, postponed terms, (4.8), (4.9) | VALID WITH MINOR FIXES (F2) |
| Section 4.4, measure of the good set | VALID WITH MINOR FIXES (F3) |
| Section 4.5, torus, dynamics, (a)–(d) | VALID WITH MINOR FIXES (F4, F5) |
| **Theorem 3** | **VALID WITH MINOR FIXES** (the statement is correct as it stands; F1–F5 concern the proof) |

## 1. Line-by-line check of Section 2

I derived every formula again. The key steps:

* **(2.1), (2.2).** \(\sum x_i\le(\sum x_i^s)^{1/s}\); \(|e_\lambda|\le e^{\sigma|\lambda|}\) on \(D_\sigma\); \(\max_xxe^{-s\delta x}=1/(es\delta)\) and \(1/(es)=3.679<4\).
* **(2.3).** For \(k\in A\): \(\max_Bp\le p_k\max_{B\cup\{k\}}(p/p_k)\le\max_Ap\cdot\max_{B\cup\{k\}}(p/p_k)\), and the last factor is \(\ge1\). The same for \(q\). The condition \(k\in A\) is needed; it is satisfied at each use.
* **(2.4), (2.5).** (2.4) is (2.3) with \(j=k\) and subadditivity of \(x^s\). The first part of (2.5) is an identity. The second part needs \(W(\{k\})\ge I_k^{-s}\), which is (3.4) later.
* **Series in \(t\).** The definition (sum over the powers of \(t\)) is multiplicative. It dominates the values at \(|t|\le1\), the averages with \(|\psi|\le1\), and the primitives.
* **Lemma 1.** \(e^{\mathrm il_ka_k}=(1+\eta_k^\pm)^{|l_k|}\). Every factor \(\eta_k^\pm\) or \(b_k\) in the expansion has \(k\in\operatorname{supp}\mu\), so (2.3) applies factor by factor. The term \((p,q)\) contributes at most \(W(\mu)e^{s\sigma|\mu|}\prod\binom{|l_k|}{p_k}\binom{m_k}{q_k}(c_su_k)^{p_k+q_k}\) (here \(c_s\ge1\) is used). The sum is \(\prod(1+c_su_k)^{N_k}\le e^\Sigma\) with \(\Sigma\le\frac{s\delta}4|\mu|\). Then \(e^\Sigma-1\le\Sigma e^\Sigma\) and \(|\mu|\le\frac4{s\delta}e^{s\delta|\mu|/4}\) give (2.8). Factorials enter only through \(c_s=6.64\ldots\).
* **Lemma 2.** With \(u_k=\frac{16}\delta\langle F\rangle_{W,k,\sigma+\delta/2}\) and \(c_1=s/(128c_s)\) one has \(c_su_k\le s\delta/8\), the hypothesis of Lemma 1 with \(\delta/2\). The coefficient of \(t^n\) in \(f_k\circ T_t\) contains only \(a^{[n']},b^{[n']}\) with \(n'\le n\), so the induction "partial sums \(\le u_k\) for all \(k\) at once" closes. Widths: \(\sigma\), \(\sigma+\delta/8\), \(\sigma+\delta/4\) (vector field), \(\sigma+\delta/2\) (\(F\)). The constant is \(16\) in (2.9) and \(1024c_s/s\) in (2.11). In (2.11) the sum over \(k\) is reorganised correctly: \(\sum_kW(\{k\})I_k^s\langle F\rangle_{W,k}=\sum_\lambda\#\operatorname{supp}\lambda\,|F_\lambda|^sW(\lambda)\cdots\). This is why one of the two factors may be measured only locally, which is essential for \(Q_n\).
* **Lemma 3.** \(X_j=|c_j|^s+\beta_j^se^{s\sigma}\le1+\beta_*^se^s=e^{s/2}\le e^{s\sigma}\). Here \(\frac12\le\sigma\le1\) and the dichotomy "\(\beta_j=1,c_j=0\) or \(\beta_j\le\beta_*\)" are used, and there is *no loss of width*. In (b) the telescoping gives \(\sum_j\alpha_j\beta_j^se^{s\sigma|\alpha|}\).
* **Lemma 4.** Geometric series. Each factor \(\omega_j-\omega_j(0)\) has \(j\in\operatorname{supp}l\subset\operatorname{supp}\lambda\), so (2.3) applies; \(\sum_j|l_j|^s\le|l|\). The constant 2 is attained (one site, \(l=1\), \(\omega=\omega(0)+a\xi\), \(a^se^{s\sigma}=\frac12\omega(0)^s\)).
* **Lemma 5.** With \(|l_k|=\max|l_j|\), the derivative of \(l\cdot\omega\) in \(v_k\) is at least \(\frac12|l_k|\ge\frac12\). The interval has length \(\le4\chi\); divide by \(2b_k\). The bound is attained (\(\omega=v/2\), \(l=1\)).

## 2. Line-by-line check of Sections 3 and 4

**(3.1)–(3.6)** are correct. Apart from (3.2) itself, only (3.3) needs \(m_0\) large (\(2^{-m_0/4}\le\beta_*=2^{-44.3}\), i.e. \(m_0\ge178\)). In (3.5), if \(\min_A\tau_j<2^{-m_{n+1}}\), then \(g_{n+1}(A)=2^{m_n-m_{n+1}}g_n(A)\) and \(2^{-m_{n+1}}\le\chi_{n+1}\). In (3.6) a coordinate which is not refined (\(b_{n+1,i}=b_{k,i}=\tau_i\)) is compensated by the drop of \(g\).

**Lemma 6.** (a) The three parts (own variable, \(\zeta_j\), \(\eta_j^{(k)}\)) are each at most \(C\delta_n^{-1}2^{-sm_{n+1}}\). For \(\eta^{(k)}\) one uses \(W_{n+1,j}(\alpha)\le W_j^I(\alpha)g_{n+1}(A)\), (3.6), the identity \(W_j^I(\alpha)g_k(A)=I_j^sW_k((0,\mathbf e_j,\alpha))\), and \(2^{sm_k}r_k\le2^{-0.3m_k}\), which is summable. (b) \(\sum_j|\partial_{v_k}\eta_j^{(i)}|\le b_{i,k}^{-1}(r_i/g_{i,k})^{10}\le2^{m_i}g_{i,k}^{-9}r_i^{10}\le2^{-3m_i}\). The sum over *all* sites \(j\) is controlled by the global quasi-norm, so nothing depends on \(|\Lambda|\). (c) is clear.

**One step.** I checked the identity \(H_n^c\circ\varphi=N_n+Z+X+Q_n^c+E\), all signs and the rescaling by hand, and also by a computer run (Section 4). \(E\) contains the contributions of \(\{Z,F\}\), \(\{X,F\}\) and \(\{Q_n^c,F\}\), as it must. The exponents:

| Requirement | Exponents | Margin |
|---|---|---|
| (4.3), divisor constant on \(B_{n+1}\) | \(-0.1+0.0005\) against \(-0.099\) (times \(m_{n+1}\)) | \(0.0005\) |
| (4.4), homological equation | \(0.12375-0.4=-0.27625\) against \(-0.27\) (times \(m_n\)) | \(0.00625\) |
| probability against rescaling | \(1-1.2375+0.125=-0.1125\) against \(-0.11\) (times \(m_n\)) | \(0.0025\) |
| \(E\), \(X_2\) against rescaling | \(-0.27+0.125=-0.145\) against \(-0.11\) (times \(m_n\)) | \(0.035\) |
| (4.7), \(q_{n+1}\) | \(-0.5\) against \(-0.4\) (times \(m_{n+1}-m_n\)) | \(0.1\) |
| sum of the gains | \(4\cdot0.11=0.44\) against \(0.43\) | \(0.01\) |
| Markov | \(0.43\) against the threshold \(0.4\) | \(0.03\) |

The losses per step are \(\delta_n^{-1},\delta_n^{-2},\delta_n^{-3}\) and factors \(2^n\). They are absorbed by (3.2), since every margin is at least \(5\cdot10^{-4}\). The losses of width sum to \(\frac12\).

**Section 4.4.** \(\mathbb E(r_{n+1}\mathbf 1_{G_n})\le2^{-0.11m_n}\mathbb E(r_n\mathbf 1_{G_{n-1}})\), because \(G_n\in\mathfrak F_n\). Hence \(\mathbb E(r_n\mathbf 1_{G_{n-1}})\le2^{-0.43m_n-0.07m_0}\) for \(m_0\ge176\), and Markov's inequality gives \(\mathbb P(G_{n-1}\setminus G_n)\le2^{-0.03m_n-0.07m_0}\), which is summable with sum \(\le2^{-0.07m_0}\). By (4.7) the condition on \(q_n\) costs no measure.

**Section 4.5.** The recursions for \(A^{(n)},B^{(n)}\), (4.10), the bound \(f_n+C\delta_n^{-2}f_n\) of the differences, (4.11), the bootstrap for \(y_n\), the passage to the limit and the proof of (d) are correct. All estimates are in the supremum over the sites, so no constant depends on \(|\Lambda|\).

## 3. The points of special care

**(a) Quasi-norms, brackets, Lie series, flows, losses.** The algebra property is (2.4). Sections 2–4 use no bracket estimate and no Lie series (the usual estimate of a Lie series is useless in these quasi-norms, as the note says). A majorant argument for the power series in \(t\) replaces them; it is legitimate and complete. \(\Lambda\) is finite there, so the flows are flows of analytic vector fields on explicit polydiscs, with constants independent of \(\Lambda\). Infinitely many variables enter only by compactness in Section 6, and the formal sum \(P\) enters only through its finite-volume truncations. The losses are summable.

**(b) Parameters.** The coefficients are power series in \(\xi^{(n)}\) with \(\ell^s\)-control on \(|\xi_j|\le e^{\sigma_n}\). Passing to a smaller box costs nothing (Lemma 3(a)). Only first derivatives of \(\omega^{(n)}\) are used; they are obtained from coefficient sums. For the map \(v\mapsto\omega^{(n)}\) only \(\sum_j|\partial_{v_k}(\omega_j^{(n)}-v_j)|\le\frac12\) on a single box is needed. The final \(\omega(v)\) need not be continuous, and this is not claimed.

**(c) Postponed terms.**
* *Measurability.* \(G_n\in\mathfrak F_n\), and the coefficients of \(R_n\) are constant on each box \(B_n\). The event \(\{l\in\mathcal B(B_{n+1}(v))\}\) is \(\mathfrak F_{n+1}\)-measurable. For \(0<|l|\le K_{n+1}\) it is contained in \(\{|l\cdot\omega^{(n)}(v)|<2\chi_{n+1}\}\).
* *Uniformity.* Given \(\mathfrak F_n\), \(v\) is exactly uniform in \(B_n\); there is no conditioning on later events. On \(B_n\) the function \(\omega^{(n)}\) depends only on \(H_k\), \(k<n\), and is one fixed \(C^1\) function. So Lemma 5 gives \(\mathbb P\le4\chi_{n+1}/b_{n,k}\le4\cdot2^{m_n}\chi_{n+1}g_{n,k}\).
* *Expectation.* \(W_{n+1}(\lambda)\,\mathbb P(\cdot)\le4\cdot2^{m_n}\chi_{n+1}W_n(\lambda)\) by (3.5), for each single \(\lambda\). Summing non-negative terms gives (4.9). The weight \(g_n\) is exactly what makes this uniform over sites with \(\tau_j\ll2^{-m_n}\).
* *Is a postponed term really removed, or harmless?* Its part of degree \(0\) is multiplied by \(\rho_n^{-1}\) in each step. If its share of the quasi-norm is larger than about \(2^{-0.4m_{n+1}-0.5(m_{n+1}-m_n)}\approx2^{-0.625m_n}\) (and \(E\) does not cancel it), then \(v\notin G_{n+1}\). So \(v\in G\) is a non-resonance condition adapted to the size of the coefficients: a divisor below \(\chi_{n+1}\approx2^{-1.2375m_n}\) is tolerated only if the coefficient is smaller than about the fifth power of \(\chi_{n+1}\).
* *Resonant for infinitely many steps?* On \(G\) one has \(r_n,q_n\le2^{-0.4m_n}\to0\), and only this is used in Section 4.5. So such a term would be harmless. In fact it does not occur for almost every \(v\in G\). By (d), \(\mathbb P(v\in G,\ l\cdot\omega(v)=0)\le\lim_n4\cdot2^{-m_n}=0\). If \(l\cdot\omega(v)\ne0\), then by (4.11) \(|l\cdot\omega^{(n)}(v)|>2\chi_{n+1}\) for all large \(n\), so \(l\) is no longer postponed.

**(d) Order of constants, induction, start.** The order is \(s\to c_s\to\beta_*\to c_1\) and the constants of Lemmas 1–2 \(\to\) the constant in \(\nu_n\) (it uses only (H1) and \(r_k\le2^{-0.4m_k}\), \(k<n\)) \(\to m_*\). There is no circle. The construction on \(B_{n+1}\) needs only \(B_n\subset G_n\). The start is (H2), (H3), which give \(G_0=B_0\). With explicit constants (those of Section 1, and \(C=2800\) in \(\nu_n\)), all conditions "\(m_0\) large" hold for all \(n\) once \(m_0\ge4\cdot10^4\): I checked \(n=0\); the margins increase with \(m_0\) and with \(n\). The condition that decides is \(s\delta_nK_{n+1}\ge m_n\).

**(e) The torus.** The convergence is uniform on \(|\mathrm{Im}\,\theta_j|\le\frac12\); the flow on the torus is linear with frequency \(\omega=\lim\omega^{(n)}(v)\); the bounds in (b), (c) are correct. Theorem 3 does not claim that \(\mathbf K\) is injective. This would follow at once from (b), since \(\sum_l|A_{k,l}||l|\le|A_k|_{k,1/2}^{10}\le2^{-2m_0}\). The note proves injectivity in Section 6.2(iv) by the same argument for \(g\); I checked it.

**General points.** No constant is used before it is chosen. None depends on the volume, the step or the site.

## 4. Attempts to break the statements; numerical tests

*By hand.*
* One site, \(H=I(vy+\epsilon\cos\theta)\). The exact torus is \(B=-(\epsilon/v)\cos\theta\). With equality in (H2), the set where \(|\epsilon/v|>2^{-2m_0}\) has probability at most \(2^{-2m_0-9}\). This fits (b) and \(\mathbb P(G)\).
* An exactly resonant pair (\(v_1=v_2\), a term \(\cos(\theta_1-\theta_2)\)): the coefficient is multiplied by \(\rho_n^{-1}\) in every step, so \(v\) leaves \(G\), as it must.
* Locking (\(l\cdot\omega(v)=0\) on a set of positive measure in \(G\)) is excluded by (d).
* \(N\) independent copies: \([R_0]\) and the failure probability both grow like \(N\). Consistent.
* \(\tau_j\to0\) at one site: without a weight growing with \(1/\tau_j\) in (H2) the theorem would be false. The weight is there.

*By computer (evidence, not proof; scripts are in the output folder).*
* `test_sec2.py`: Lemmas 1–3, (2.3), (2.4) with an independent implementation of the series and saturated hypotheses: no violation. (2.7), (2.10) and Lemma 3 are attained almost exactly.
* `test_sec3.py`: (3.1), and (3.3)–(3.6) for 20000 random \((\tau,I,A,k,n)\): no violation.
* `test_thresholds.py`: all conditions "\(m_0\) large" with explicit constants, as stated in 3(d).
* `test_volume.py`: (2.9), (2.11) on chains of 2 to 64 sites with a purely local \(G\): the ratios of the two sides do not grow with the volume (they settle at 0.027 and 0.078).
* `toy_kam.py`: the scheme on two sites with one mode postponed for three steps. The mode grows by \(\rho^{-1}\) per step and is then removed. The error of \(\Psi_n(\theta,0)\) in the invariance equation of \(H_0\) then falls from \(1.1\cdot10^{-3}\) to \(2.8\cdot10^{-6}\) to \(4.5\cdot10^{-8}\). This confirms the signs, the rescaling, (4.1) and the recursion for \(\Psi_n\).
* `realsize_multi.py`: up to five consecutive steps at true size (\(m_0=40000\), three sites, (H1)–(H3) saturated, true boxes, weights and decisions, divisors just above and just below \(\chi_{n+1}\)). In all 74 completed runs (318 steps, 32 of them with postponed terms) Lemma 6 and (4.2)–(4.7) hold. (4.4) is attained up to a small factor.

## 5. Findings and corrected text (all minor)

**F1. Lemma 4, hypothesis. Trivial.** For \(\nu=0\) the condition \(2|l|\nu\le|l\cdot\omega(0)|^s\) admits \(l\cdot\omega(0)=0\).
*Text:* "Let \(\lambda=(l,m,\alpha)\) with \(l\ne0\), \(l\cdot\omega(0)\ne0\) and \(2|l|\nu\le|l\cdot\omega(0)|^s\)." In Section 4.2 \(|l\cdot\omega^{(n)}(c_{n+1})|\ge\chi_{n+1}>0\).

**F2. Section 4.3, first paragraph. Minor: missing line.** "by (3.2) \(s\delta_nK_{n+1}\ge m_n\)" does not follow from (3.2) as written, because of the factor \(m_n\).
*Text:* "Since \(m_n\le C2^{10^{-4}m_n}\), we have \(m_n/(s\delta_n)=320\cdot2^nm_n\le C2^n2^{10^{-4}m_n}\le2^{m_n/2000}\le K_{n+1}\) by (3.2) with \(a=4\cdot10^{-4}\)."

**F3. Section 4.4. Trivial: convention.** \(r_{n+1}\) is defined only on \(G_n\).
*Text:* "We put \(r_{n+1}=0\) outside \(G_n\); \(\mathfrak F_{n+1}\) is finite, so all expectations are finite."

**F4. Section 4.5, end of "Convergence". Minor: missing half-line.** "(b) holds" needs the passage to the limit.
*Text:* "The Fourier coefficients of \(A_k^{(n)}(\cdot,0)\), \(B_k^{(n)}(\cdot,0)\) converge to those of \(A_k\), \(B_k\); as \(\sigma_n\ge\frac12\), (b) follows from (4.10) and Fatou's lemma."

**F5. Section 4.5, "Dynamics". Minor: missing half-lines.** The existence of \((\theta_n,y_n)\) on all of \([-T,T]\) and the Lipschitz constant are not explained.
*Text:* "\(H_n\), at the parameter \(v\), is analytic in a neighbourhood of \(\{\theta\in\mathbb T^\Lambda,|y|_\infty\le1\}\); as \(|y_n|_\infty\le2Tr_n^{10}<1\), the solution exists on \([-T,T]\)." And: "\(\sum_{l,m}(|l|+|m|)|A^{(n)}_{k;l,m}|\le|A_k^{(n)}|_{k,\sigma_n}^{1/s}\), because \(x\le e^{x/2}\); the same for \(B^{(n)}\)."

*Optional remarks for the author.*
1. Say that for almost every \(v\in G\) each \(l\) is postponed only finitely often (argument in 3(c)). Many readers will ask this first.
2. \(\omega\) is a pointwise limit on \(G\) of Borel functions, so the event in (d) is measurable.
3. \(m_*\) is about \(4\cdot10^4\) with these constants, so \(\varepsilon_0\) in Theorem 1 is at most about \(2^{-200000}\). It is honest to say so once.

## 6. Interface with the rest of the note (read, but not my part)

The hypotheses of Theorem 3 are the ones verified in Section 5.5:
* \(\tau_j\in2^{-\mathbb N}\) and \(\tau_j\le\varepsilon^{1/2}\le2^{-m_0}\);
* \(v\) is uniform on each \(B_0\), because \(\mathcal G_N^1\) is a union of whole boxes;
* \(R_0\) has no monomials in \(\xi\) only, and the part of \(T\) with \(l=0\), \(|m|=1\) is put into \(R_0\), not into \(\zeta\);
* (5.8), (5.10) with \((1+K\kappa)s-1>3\), and (H1)–(H3).

The conclusions (a)–(d) are used as they are stated. One half-line is missing in Section 5.7 before (5.12): the values \(\xi(v)\) have to be inserted into \(a_k,b_k\) before (2.7) is used with the weight \(W^I\) (as in Section 4.5). While reading I also followed Lemmas 7–9, Section 6 and Section 7 with pencil and have no objection, but this is not a complete audit of those sections.

## 7. The author's own list of corrections

After forming the opinion above I read the author's `CORRECTIONS.md`. Its items 12 and 15 concern my part and agree with F2 and with my threshold for \(m_0\); item 14 agrees with the remark on Section 5.7. Nothing there contradicts this report.

## 8. Not checked

Novelty, the literature, and Section 9. The numerical runs are evidence only; the verdict rests on the derivation by hand, which I did three times.
