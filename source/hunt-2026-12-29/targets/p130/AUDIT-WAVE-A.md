*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is version 9 of `NOTE-WAVE-RANDOM-POTENTIAL.md`; [A] is `RESULT.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`. The findings F1 and F2 are corrected in the published version. sha256 of the original report: ee02ba4244f6df0868996a46dd877a05bcf11a5dfe926397262b944773fa1b36.*

# Audit of `NOTE-WAVE-RANDOM-POTENTIAL.md`: Section 4 (KAM theorem, Theorem 2) and Section 5.1

Object: version 9 of the note, sha256 6f07fe66…a0711dc (checked). Written 30 December 2026.
I did not look at any other report on this text.

## 0. Result

**Part as a whole: VALID WITH MINOR FIXES.**

I found no gap and no wrong estimate in Sections 4.1–4.9 and 5.1. The proof is complete in itself: nothing in it is quoted from [A] or [B]. The fixes are one misprint in a display (F1) and one missing hypothesis in the wording of Lemma 4.5 (F2), which is satisfied wherever the lemma is used. Neither changes a constant, an argument or a later statement.

What this rests on:
- Every line was derived by hand at least twice, the second time directly from the raw text.
- For the steps I consider critical (Lemma 4.6(b), Lemma 4.6(c), the weight inequality of Lemma 4.7) I give second derivations in Section 4.
- Computer tests, exact where possible, looked for counterexamples to each lemma and followed the scheme over two levels (Section 6). None was found. These tests are not proofs.

**Version 10.** A newer text, version 10 (sha256 52f21054…dbf61425) was uploaded during the audit. I compared it after the verdict was fixed. Sections 2, 3, 4 and 5.1 are identical to v9, byte for byte. So the verdict holds for v10 without change, and F1 and F2 are still present there. In 5.2 only part (c) changed. Its new argument uses (5.9), that is Theorem 2(b), exactly as stated. I did not read the list of changes that comes with v10.

## 1. Verdicts

| Statement | Verdict | Remark |
|---|---|---|
| (4.1)–(4.3), uniqueness of the coefficients | VALID | |
| Lemma 4.1, (4.4), (4.5) | VALID | equality occurs in Lemma 4.1, so (4.4) is exactly what is needed |
| Lemma 4.2 | VALID | |
| Lemma 4.3 | VALID | |
| (4.7), Lemma 4.4 | VALID | |
| Lemma 4.5 | VALID WITH MINOR FIXES | F2, wording only |
| Numbers of 4.4, (4.8), classes, boxes, use of (4.9) | VALID | |
| Lemma 4.6 (a), (b), (c) | VALID | second derivations below; the exponent in (c) is sharp |
| 4.6: (4.12)–(4.16) | VALID | |
| Lemma 4.7, (4.17) | VALID | second derivation of the weights below |
| 4.7: estimate of the rest of \(R_{n+1}\) | VALID WITH MINOR FIXES | F1, misprint |
| 4.8: measure of the good set | VALID | |
| Lemma 4.8, (4.18)–(4.20) | VALID | |
| Theorem 2, (a)–(e) | VALID WITH MINOR FIXES | only F1 and F2, both in its proof; the statement is correct as it stands |
| (5.1)–(5.3), boxes \(B_0\), (H1) | VALID | |
| Lemma 5.1 | VALID | |
| Choice of \(m_0\), (5.5), (5.6) | VALID | |
| Interface (3.3) → 5.1 | VALID | |
| Interface Theorem 2 → 5.2 | VALID | |

There is no proposition or corollary in this part.

## 2. Findings

**F1 (misprint, cosmetic). Section 4.7, last display.** The text writes \(3\cdot2^{0.105m_n}\|[\![B^{\rm bad}]\!]'_{\sigma'}\|\le3\cdot2^{0.105m_n}(S_1+S_2)\), but \(S_2\) is then defined with \(\sigma'-\delta_n\). With \(\sigma'\) on the left the inequality does not hold in general: for the classes with \(|c_{\rm low}|>K_n\) the norm with \(\sigma'\) is larger than \(S_2\). The next sentence of the text says what is meant. It is enough to replace the index \(\sigma'\) in the display by \(\sigma'-\delta_n\). Written out:

> By Lemma 4.7 with \(\sigma''=\sigma'-\delta_n\) the contribution of \(\rho_n^{-1}B^{\rm bad}\) is at most \(3\cdot2^{0.105m_n}\|[\![B^{\rm bad}]\!]'_{\sigma'-\delta_n}\|\le3\cdot2^{0.105m_n}(S_1+S_2)\), with \(S_1\) as in the text and \(S_2=\sum_{|c_{\rm low}|>K_n}g_n(c)[\![B^{\rm bad}]\!]'_{\sigma'-\delta_n}(c)\).

**F2 (wording, cosmetic). Lemma 4.5.** "For every Hamiltonian \(G\)" should read "for every Hamiltonian \(G\) with \(\|[\![G]\!]_{\sigma+4\delta}\|_g<\infty\)". Without this \(G\circ\varphi^t\) need not be defined. The lemma is applied only to \(T^{(i)}\) and \(Y_i\), whose norms are finite. (In Lemma 4.3 the same convention is implicit: where the right side is finite, the series for \(w\circ T\) converge absolutely.)

**Remarks (no change is necessary).**
- R1. \(\mathcal D_\sigma\) is a subset of the phase space \(\mathbb C^{2N}\) in 4.2–4.6 (there \(y_j\) is a function of \(z,\bar z\)), but a polydisc in \(\mathbb C^{3N}\) in the proof of Lemma 4.4 and in the Lipschitz estimate of 4.9. Both uses are correct. Half a sentence would help the reader.
- R2. In 5.1 one could add that (5.3) maps \(\mathcal D_1\) of level 0 into the domain of \(\Xi\), since \(|q_j|\le I_j^{1/2}e\beta_{0,j}\le e\,j^{D-M/2}\le Rj^{-3/2}\) by (5.1). The proof needs this only near the torus, and there 5.2(b) contains it (\(|\mathbf q'_j|\le2j^{-3/2}\), \(2\le R\)).
- R3. The constant 16 in Lemma 4.6(c) can be 8 (Section 4). The exponent cannot be improved under (4.10).
- R4. "\(m_0\) large" is a finite list of conditions which depend on \(c'\) only. For \(c'=1/1000\) all of them hold from \(m_0=16\,546\,495\) on (computed with 60 digits for the levels 0 to 11). The decisive one is \(\Gamma_n\le2^{0.0005m_n}\) at level 0. This agrees with the order of magnitude \(2\cdot10^7\) named in Section 8, item 7.

## 3. The points of special care

**(a) Sections 4.1–4.3.**
- *Lemma 4.1.* The coefficients are \(\prod_j\binom{c_j}{q_j}\varsigma^{q_j}\), each \(\lambda\) occurs once, and \(1+\varsigma^sE^{2s}\le E^{2s}\) for \(E\ge e^{1/2}\) is exactly (4.4).
- *Classes in Lemma 4.3.* Replacing the factor \(x_i\) by \(e_{\nu_i}\) changes the class by \(c(\nu_i)-c(l_{x_i})\). For \(x_i=y_k\) we have \(l_{x_i}=0\), which is right, since \(y_k\) carries no charge. With \(c_0=c(\mu)-c(l_x)\) the class index of the result is \(c_0+c_1+\dots+c_q\), as claimed.
- *Loss.* A monomial has \(\sum_j(|l_j|+m_j)\le|\mu|\) factors. The \(s\)-th powers of the coefficients are summed over the subsets, so the number of subsets enters linearly: \(\binom{|\mu|}q\le|\mu|^q/q!\le(s\delta)^{-q}e^{s\delta|\mu|}\). The supremum over \(x\) and the inner sums separate because the site of \(x_i\) lies in \(\operatorname{supp}\mu\), so (4.5) applies, and because \(\varkappa\ge1\).
- *Lemma 4.4.* The majorant recursion is correct: the coefficient of \(t^q\) of \(X\circ(\mathrm{id}+u)\) contains only \(u^{[1]},\dots,u^{[q]}\), and the factor \(1/(q+1)\) is dropped. The series solves the equation in \(\mathbb C^{3N}\), and by tangency the solution stays on \(\{1+\varsigma y_k=z_k\bar z_k\}\). So the expansion with (4.2) is legitimate.
- *Lemma 4.5.* \(\{x,G\circ\varphi^t\}=\{x\circ\varphi^{-t},G\}\circ\varphi^t\) holds on \(\mathcal D_{\sigma+\delta}\), which \(\varphi^t\) maps into \(\mathcal D_{\sigma+2\delta}\), where \(\varphi^{-t}\) is defined. \(\{u_x^-,G\}=(u^-\triangleright X_G)_x\) is the derivation property. Uniqueness of the coefficients is needed, and it is available, to apply the second half of Lemma 4.2 to the series which was estimated.
- *Constants.* \(4\), \(2/\delta\), \(16/\delta\), \(128/(s\delta^3)\) do not depend on \(N\), \(I\), \(\beta\) or \(\varsigma\).

**(b) Section 4.4.**
- *Numbers.* \(\frac34c'\cdot sD=\frac15\) gives (4.8), also for \(n=0\) by the choice of \(J_{-1}\). \(\frac1{10}+\frac1{30}=\frac4{30}\) gives \(\varsigma_{n+1}=\rho_n\varsigma_n\). \(\sigma_n\ge1-\frac{804}{4096}\). \(h_{n,j}\ge\frac122^{-m_n}\) for \(j\le J_n\) holds in both cases \(i=0\) (by (4.9)) and \(i\ge1\) (by minimality of \(i\)).
- *(a)* (4.11) needs \(48\le2^{0.05m_n}\), i.e. \(m_n\ge112\). Classes with \(c_{\rm low}=0\) are never bad and have \(|D_l|\ge\frac35\).
- *(b)* The direction \(e\) has components only in the coordinates \(j\le J_n\) with \(l_j\ne0\), so only faces with \(h_{n,j}\ge\frac122^{-m_n}\) occur. There are at most \(|c_{\rm low}|\) of them, which cancels the \(1/|c_{\rm low}|\) of the interval length.
- *(c)* \(4\cdot2^m(2\psi+2\chi/\psi)\) with \(\psi=\chi^{1/2}=2^{-1.95m}\) is \(16\cdot2^{-0.95m}\). The exponent is right.
- *Used properties of \(\omega^{(n)}\).* Only (4.10) on \(B_n\): the derivative bound in (a), (b), (c), \(|\omega_j-j|\le\frac15\) in (a), and the decay \(\frac1{5j}\) in (c). By (4.16) all changes together are at most \(\sum_n2^{-9m_n}/j\) and \(\sum_n2^{-5m_n}\), and (H1) leaves room for them. The decay in \(j\) survives because one version of the norm carries \(\varkappa_k=k\).

**(c) Section 4.6.**
- *Feedback.* \(T^{(i)}\) is \(R_n+Q_n+\sum_{i'<i}E_{i'}\) without the parts \(Y_{i'}\) which have been removed. So \(E^Q\), \(E^{\rm bad}\) and \(E^Z\) of earlier substeps do act again. They are in the majorant, because \(\hat e_i\) contains the full \(\hat e_{i'}\), \(i'<i\), and not only the good parts.
- *Majorants.* The set of bad classes enters only through "a part of a series is not larger than the series". Therefore \(\hat y_i,\hat e_i,\hat b\) are functions of \(\hat r_n,\hat q_n\), i.e. of \(B_n\). Since the bad set is the same in all 200 substeps, no monomial of a bad class is ever divided by a small divisor.
- *Norms.* One substep gives \(C\delta^{-3}2^{(0.0039-0.01)m}\le2^{-0.006m}\). (4.14)–(4.16) follow, with \((2\epsilon)^{1/s}=4^{1000}2^{-10m}\).

**(d) Section 4.7.** The exponents in units of \(m_n\), to be compared with \(\epsilon_{n+1}\sim2^{-0.04m_n}\):

| Part | rescaling | classes and weights | size before | total |
|---|---|---|---|---|
| \(Q'\), \(\lvert m\rvert\ge2\) | −0.1 | +0.005 | −0.01 | −0.105 |
| \(Q'\), \(\lvert m\rvert\le1\), \(a_n\ge3\) | +0.1 | −0.18 | −0.01 | −0.09 |
| \(Y_{200}\) | +0.1 | +0.005 | −1.21 | −1.105 |
| \(B^{\rm bad}\), expectation | +0.1 | +0.005 | −0.95 | −0.845 |

- *Types.* The types are exhaustive. \(a_{n+1}\le a_n\), so terms of type \(Q\) can become type \(R\), and the text takes this into account (\(\rho_n^{-1}Q'\) contributes to \(\hat r_{n+1}\)). Terms of type \(R\) stay of type \(R\).
- *Role of \(g_n\).* A monomial with one high mode \(k\), \(d_k=1\), and only low partners has no other factor that compensates \(\phi(k)\). But then \(|p(l)|\) is comparable with \(k\), and the quotient of the weights \(g\) compensates it. This is the reason for \(g_n\) (Lemma 4.8 uses it in the same way), and the factor \(e^{-|p|/4}\) of Proposition 3.1 pays for it in Lemma 5.1.
- *Number of classes.* \(\nu_a\le J_{n+1}+1\) for \(a\le2\) holds also for monomials with \(|m|\ge2\), because only the high part of \(l\) matters. For \(a\ge3\) the factor \((3J_{n+1})^a\) is beaten by \(2^{-(a-2)m_n/5}\), since \(3\cdot2^{0.004m_n}\ll2^{m_n/5}\).

**(e) Section 4.8.** \(\hat b\) is \(\mathfrak F_n\)-measurable, and \(v\) is uniform in \(B_n\) conditionally on \(\mathfrak F_n\). So \(\mathbb E(S_1|\mathfrak F_n)=\sum_cg_n(c)\hat b(c)\mathbb P(c\text{ bad}|B_n)\), and (c) applies to each term. Markov's inequality gives at most \(12\cdot2^{0.105m_n}\cdot65\cdot2^{-0.95m_n}/(2\cdot2^{-0.04m_n})=390\cdot2^{-0.805m_n}\le2^{-0.7m_n}\). \(S_2\le e^{-s\delta_nK_n}\|\hat b\|\) is correct, because every monomial in such a class has \(|\mu|>K_n\).

**(f) Section 4.9.**
- *Lemma 4.8* is correct in all cases. (4.18) follows by telescoping: \(\sigma^{(i)}-\sigma^{(i+1)}=4\delta_n\) pays for one estimate and all later compositions, and the result holds even with \(\sigma'+\delta_n=\sigma_{n+1}+5\delta_n\).
- *Change of scale.* \(z,\bar z\) are not rescaled, \(y=\rho_ny'\) multiplies the coefficient at \((l,m)\) by \(\rho_n^{|m|}\le1\), the domain of level \(n+1\) lies in that of level \(n\), and \(y=0\) on \(|z|=1\) at every level. So (4.19) and the convergence at \(y=0\) are correct.
- *Dynamics.* The bootstrap closes: \(|y_k|\le\mathsf T2^{-9m_n}\le1<e\), \(|z_k|^2\le1+\varsigma_n<e\). The Lipschitz constant is uniform in \(n\) since \(\sigma_n\ge\frac34>\frac12\). All approximate solutions stay in one compact set, on which the vector field of \(H_0\) is continuous. So the limit is a solution for all times.
- *(c), (d), (e).* (c) is (4.20) for \(n=0\). (d): \(4\cdot2^{m_n}\cdot2\cdot2^{-2m_n}\), on boxes \(B_n\subset G_{n-1}\), where (4.10) holds. (e): the signs are right (\(d\alpha=\mathrm i\sum I_kdz_k\wedge d\bar z_k\), \(\iota_{X_F}d\alpha=-\varsigma dF\)), and the primitive is a single-valued function on the phase space.

**(g) Section 5.1.**
- *Step 1.* I recomputed all exponents, including the identity for \(k^{M-3}(n_1/k)^{M/2}\prod n_i^{-(M-3)/2}\) and the use of (5.1). *Step 2.* Within a family \(\gamma\) is determined by \(n_1\) and also by \(n_2\); the bound \(J_0+1\) for the number of classes is attained in examples. *Step 3.* The sums converge, with constants depending on \(K,c_0,p_{\max},M\).
- *Order of the choices.* \(K\to c',D\to M\) (with (5.1)); \(r_0,\rho,R\) are absolute numbers; then \(C(\rho,p_{\max})\to C_2\to|\mu|\) small \(\to m_0\) from (5.5) \(\to\) boxes \(B_0\to\) Theorem 2. There is no circle: \(m_*\) depends on \(c'\) only, (4.9) needs \(m_0\) large depending on \(c_0\) (said in the text), and \(C_2\) depends neither on \(m_0\) nor on \(N\), because \(P'\) does not depend on \(m_0\) and the weights enter only through \(\beta_{0,j}\le j^D\), \(g_0\le(1+|p|)^{sD}\).
- *(5.6).* \(c'+\frac1{30}+\frac1{100}\le0.0444<\frac1{22}\), and \(22s=0.022\ge\frac1{50}\).

**(h)** See Section 6.

**General questions.**
- *Order and dependence of the constants.* No constant is used before it is chosen. Section 4 uses only \(c'\), \(m_0\) and absolute constants, and \(m_*\) is the largest of finitely many thresholds which depend on \(c'\) only. No constant depends on \(N\), on \((I_j)\) or on the box.
- *Assumptions.* The proof of Theorem 2 uses (4.9), (H1), (H2) and \(m_0\ge m_*\). All are stated. I found no hidden genericity or smallness assumption.
- *Strength of the statements.* Apart from the wording in F2, no sentence claims more than is proved.
- *Quoted theorems.* There are none in this part. Only standard facts are used: Markov's inequality, uniqueness for ordinary differential equations, Cartan's formula, Cauchy's estimates.

## 4. Second derivations

**Lemma 4.6(b), by the divergence theorem.** Let \(f=D_l\) on \(B=B_n\), \(h=\max(-\chi,\min(\chi,f))\), \(e\) as in the text. Then \(|h|\le\chi\), and \(\partial_eh=\mathbf 1_{\{|f|<\chi\}}\partial_ef\ge\frac12|c_{\rm low}|\mathbf 1_{\{|f|<\chi\}}\) almost everywhere. Hence

\[ \tfrac12|c_{\rm low}|\operatorname{vol}\{|f|<\chi\}\le\int_B\partial_eh=\int_{\partial B}h\,e\cdot\nu\,dS\le\chi\sum_{j\le J_n,\,l_j\ne0}2\,\frac{\operatorname{vol}B}{2h_{n,j}}\le2\cdot2^{m_n}\chi|c_{\rm low}|\operatorname{vol}B . \]

This is (b) with the same constant, without lines and without a parametrisation (for \(\le\chi\) let \(\chi'\downarrow\chi\)). The same proof holds for \(D_\infty\).

**Lemma 4.6(c), ordered by the size of \(D_\infty\).** Let \(0<|c_{\rm low}|\le K_n\) and let \(c\) be bad for \(B_{n+1}(v)\). By (4.11) there is \(l\in\mathcal L_n(c)\) with \(|D_l(v)|<2\chi\). Let \(x_0=2\chi+\chi^{1/2}\).
- Case I: \(|D_\infty(v)|\le x_0\). By (b) this has probability at most \(4\cdot2^mx_0\). It contains the vector without high part.
- Case II: \(|D_\infty(v)|>x_0\). Then \(\frac2{5\underline a(l)}\ge|D_\infty-D_l|>\chi^{1/2}\), so \(\underline a(l)<\frac25\chi^{-1/2}\). Since \(l\) is determined by \(c\) and \(\underline a(l)\), at most \(\frac25\chi^{-1/2}\) vectors come into question, each with probability at most \(8\cdot2^m\chi\).

Together \(2^m\chi^{1/2}\bigl(4+8\chi^{1/2}+\frac{16}5\bigr)\le8\cdot2^m\chi^{1/2}=8\cdot2^{-0.95m}\). ∎

*The exponent is sharp under (4.10).* Let \(\omega_j=j+v_j\), \(v_1\in[-2^{-m},2^{-m}]\), and for \(j>J_n\) let \(v_j\) be restricted to a negligibly short interval inside \(|v_j|\le1/(5j)\) with one end at \((-1)^j/(5j)\). This is allowed, since (4.9) concerns only \(j\le J_n\). Take the class with \(l_{\rm low}=\mathbf e_1\) and the high parts \(\mathbf e_a-\mathbf e_{a+1}\) (charge \(0\), momentum \(-1\)). Then \(D_\infty=v_1\) and \(D_l\approx v_1+(-1)^a\bigl(\frac1{5a}+\frac1{5(a+1)}\bigr)\). The set where some \(|D_l|<\chi\) is a union of intervals which are disjoint for \(a\lesssim\chi^{-1/2}\). Its probability is \(\approx1.26\cdot2^m\chi^{1/2}\) (computed for \(\chi\) from \(2^{-16}\) to \(2^{-32}\)). So the lemma does not claim more than is true, and the text's constant 16 is safe. (For charge \(\pm2\) the classes with \(|c_{\rm low}|\le K_n\) that can be bad are small, because \(a+b=|p_1|\) is at most about \(K_nJ_n\). The pairs \(\mathbf e_a-\mathbf e_b\) are the critical case.)

**Weights of Lemma 4.7, without case distinctions.** Let \(A=J_{n-1}<B=J_n\) and \(\psi(x)=\frac{1+x/A}{1+x/B}\), \(x\ge0\). \(\psi\) is increasing and concave with \(\psi(0)=1\). So \(\psi(x+y)\le\psi(x)+\psi(y)-1\le\psi(x)\psi(y)\) and \(\psi(rx)\le r\psi(x)\) for \(r\ge1\). Moreover \(\phi(k)\le2\psi(k)\) and \(\psi(i)\le2\phi(i)\). The quotient of the weights \(g\) is \(\psi(|p(l)|)^{-1}\). If \(d_k(\mu)=1\) and \(i\) is the largest other index with \(l_i\ne0\), then \(k\le|p(l)|+(|\mu|-1)i\), hence

\[ \phi(k)\le2\psi(|p(l)|)\,\psi((|\mu|-1)i)\le4(|\mu|-1)\,\psi(|p(l)|)\,\phi(i),\qquad\Omega\le\frac{\phi(k)}{\phi(i)\,\psi(|p(l)|)}\le4|\mu| \]

(and \(\Omega\le2\) if there is no such \(i\)). This is weaker than \(3|\mu|\) but sufficient: \((4x)^{sD}e^{-3s\delta x}\le\bigl(\frac{4D}{3e\delta}\bigr)^{sD}\le(D/\delta)^{sD}=\Gamma_n\). ∎

## 5. Interfaces

- **(3.3) → 5.1.** For \(k\in\operatorname{supp}\gamma\) (3.3) gives \(\varkappa_k\|P'_\gamma\|_{(i)}\le2\varepsilon k^{-3}r_0^{2-|\gamma|}e^{-|p|/4}\Pi(\gamma)^{3/2}\) for \(i=0,1\) with \(\varkappa_k=k^{1-i}\). This is exactly what Step 1 uses, with \(r_0=e^{-6}\rho\) and \(\varepsilon=C|\mu|\) from Lemma 2.2. \(\|\cdot\|_{B_0,2^{-m_0}}\le\|\cdot\|_{(1)}\), in the parameters \(\tilde v_i\).
- **Coordinates.** \(\{z_j,\bar z_j\}=\mathrm i/I_j\), \(l(\gamma)=\alpha'-\alpha\), \(p(l(\gamma))=p(\gamma)\) and \(D_\gamma=l\cdot\omega^{(0)}\) are consistent between Sections 3 and 4. (H1) is Lemma 2.1(a).
- **Theorem 2 → 5.2.** (5.7) uses (d), with \(n_i\) independent of \(N\). (5.9) uses (b), \(\frac{22}{300}\ge\frac1{15}\). The frequency bound uses (c), \(\frac8{50}\ge\frac17\). 5.2(d) uses (e), and \(\varpi=\alpha\) with the correct sign. The measure bound follows by summing over the boxes \(B_0\).

## 6. Attempts to break the statements

| What | Amount | Result |
|---|---|---|
| (4.2), (4.3), Lemmas 4.1–4.3, exact algebra, \(s\) from 0.001 to 0.99, \(\varsigma\) at the limit of (4.4), random classes and weights | 3 seeds: each 150 products and brackets, 8000, 6000 and 500 examples | no violation; Lemma 4.1 and the first inequality of 4.3 attained |
| Lemmas 4.4, 4.5, tangency, identity for \(\{x,G\circ\varphi^t\}\), exact power series up to \(t^3\) | 131 examples | identities exact; ratios at most 0.06 |
| \(\Omega\le3\lvert\mu\rvert\), \(a\ge3\), Lemma 4.8, exact rationals, random and extreme (one high mode with compensated momentum, pairs, many factors) | 60000 | worst \(\Omega=2\lvert\mu\rvert\); \(a\ge3\) attained |
| My version of the weights | 150000 | no violation |
| \(\nu_a(c)\), enumeration | 5 sets of parameters | within the bounds |
| Lemma 4.6(b), (c), sampling on toy boxes, up to 298 vectors in a class | 144 classes | at most 0.04 of the bound |
| Majorant recursion with the exact \(\mathcal V_\delta,\mathcal P_\delta\), 200 substeps, levels 0–4 | 4 values of \(m_0\) | (4.13), (4.14) hold already for \(m_0=6\cdot10^5\) |
| The inequalities "for \(m_0\) large" of Section 4, 60 digits, levels 0–11 | 32 inequalities, 3 values of \(c'\) | all hold from \(m_0=16\,546\,495\) on for \(c'=1/1000\) |
| Whole scheme as formal series in the size of the perturbation, exact, two levels with rescaling | 15 examples without and 21 with postponed charge vectors at the first level | (4.12) agrees with the direct computation; the torus is invariant for the original \(H_0\) with \(\omega^{(2)}\) and its actions are exactly \(I_j\), to the truncation order |
| (5.4) with an explicit constant and true exponents, \(m_0\) from 300 to \(10^8\) | 200000 | no violation |
| Families of Lemma 5.1, enumeration, degrees 4–6 | 5 sets of parameters | \(J_0+1\) attained; \(\sum(k/n_1)^2\le4n_3\) |

**Norms over two levels (item (h)).** I used the true parameters \(s=c'=1/1000\), \(m_0=2\cdot10^7\), so \(J_0=2^{20000}\), \(J_1=2^{80000}\), \(J_2=2^{320000}\), with sites as exact integers. The Hamiltonians consisted of the critical monomials: several pairs of high modes with one fixed difference and the same low part, one high mode with one to four low factors, one high mode whose momentum is compensated by 2, 3, 10 or 1000 factors at a low site, three and more high modes, \(y_iy_j\), \(y_i\) with low factors, and purely low ones. The actions were \(I_j=j^{-M}\) with \(M\in\{4\cdot10^6,10^7,0,-3\}\). Coefficients were taken positive (no cancellations) and every divisor as small as Lemma 4.6(a) allows. There were two substeps at level 0 and one at level 1, and in about half of the cases one class was declared bad at level 0.

In all 484 trials (seeds 1 and 101–104) there was no violation. The norms of the new terms stayed far below the majorants, and those of level \(n+1\) below (4.17). The factor for a bad class was below \(3\cdot2^{0.105m_n}\).

I also tried to break Theorem 2 by hand with infinitely many pairs \((a,a-p)\) in one class resonant with one combination of low modes, with increasing or very rapidly decreasing \(I_j\) (only \(W_k\) sees them), with \(\tau_j\) tiny for high \(j\), and with \(N<J_0\) or \(N\) enormous. In each case the hypotheses exclude it or the proof covers it.

## 7. Limits of this audit

- Sections 1–3, 5.2, 6–9 and the appendices were read or used only as far as the interfaces need them. I did re-derive the estimate (3.7)–(3.8) behind (3.3).
- The two-level norm test uses upper bounds (no cancellations, partial sums of the Lie series up to second order). Tests of this kind can find errors but cannot prove the statements. The verdict rests on the derivations by hand.
- Scripts and logs are in `checks/wave-audit-a`.
