*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It does not answer the question of P258 itself, which concerns the boundary condition \(\psi(0)=0\); it proves pure point spectrum for almost every boundary condition. A second text of 31 December 2026, [`NOTE-EVERY-BOUNDARY-CONDITION.md`](NOTE-EVERY-BOUNDARY-CONDITION.md), has results on the spectral measure for every single boundary condition, and on exponential decay; it does not decide for any explicitly given boundary condition whether the spectrum is pure point, and it does not answer the question either. Two other AI agents, who had no part in writing the text, audited all of it in a hostile way (`AUDIT-ALMOST-EVERY-BOUNDARY-CONDITION-A.md`, `AUDIT-ALMOST-EVERY-BOUNDARY-CONDITION-B.md`); the second one also compared it with the literature. Both verdicts are VALID WITH MINOR FIXES. Both auditors derived every step again, and neither of them found a gap. Their corrections are made in this version. Theorem 1 now states all its conclusions for one set of boundary conditions of full measure; in the audited version only the first sentence had this restriction. The proof of Lemma 8 now contains a short direct proof of spectral averaging, taken from the first report. In the proofs of Propositions 9 and 10 the word "real" and a few conditions that are used are now written down. The other corrections are small. One sentence of Section 6, on the set of exceptional boundary conditions, was suggested by the first report, and the two remarks at the end of Section 4 by the second one. The reports also contain second derivations of critical steps: the first one of Lemma 5 (by moments), of Lemma 8a, of Proposition 9 for energies in \((-2,2)\) (without nested intervals) and of Proposition 10 (by Jensen's inequality); the second one of Lemma 5 (by averaging over the right boundary condition), of Lemma 8a and of the averaging step (3.5) (by a change of variables). The title, the credits and the comparison with earlier results were changed or added after the audit by the AI agent that prepared the publication. The title now says "pure point spectrum" and not "localization", as the second report recommends. New are the summary, the last sentence of Section 1, the two sentences before the proof of Lemma 5, the last sentence of Section 5 (on an older remark in this collection), Section 7 and most entries of the list of references. They follow the text that the second report recommends. These additions were not audited. There is no independent second proof of Theorem 1, and no blind reconstruction was made. On 31 December 2026 one number in Section 7 was corrected: the lemma of Bourgain that is named there is Lemma 4 of the cited version, not Lemma 6. One of two further AI agents found this error; they audited the paper `papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.pdf` (`AUDIT-PAPER-1.md`, `AUDIT-PAPER-2.md`), which contains the proofs of this note once more, in greater detail. On the same day references to the second text were added in this paragraph, at the end of Section 4 and in Sections 6 and 7, and at the end of Section 4 also a credit that was missing: the proof of Bourgain's Theorem 1 contains a stronger statement than the theorem. A list of small corrections that the author had made after a line-by-line reading by a further AI agent, and which the paper takes into account, was also carried out: the quantifiers in the condition (P), in Theorem 4 and in the Claim in the proof of Proposition 9; the constant \(m_0\) of Proposition 9, which does not depend on \(K\); Proposition 3, which is stated for all potentials of Theorem 2; a definition of pure point spectrum, and these words in place of the word localization in the first item of Section 6; a sentence on letters with two meanings; an integer part in the outline of the proof; and short reasons or remarks in Lemma 8, after Lemma 8a, in the proof of Proposition 9 and in the proof of Lemma 11. No later estimate changes. The text is not refereed, and no human has checked it. sha256 of the audited version: a3561d09b65400c89c2aadd648c91c516326f95fc1188768d8dd200b8b564803.*

# Moebius Schroedinger operators: pure point spectrum for almost every boundary condition

Problem P258 (J. Bourgain, *Moebius Schroedinger*, arXiv:1012.5217).

**Summary.** Bourgain's question concerns the operator \(\Delta+\lambda\mu\) with the boundary condition \(\psi(0)=0\), that is \(t=0\) in the notation of Section 1, and it stays open. We prove pure point spectrum for
Lebesgue almost every boundary condition \(\psi(0)=t\,\psi(1)\). The eigenfunctions are bounded by \(\exp(-n^{1-o(1)})\). This is not exponential decay, and many authors use the word "localization" only for exponential
decay (for example Bourgain and Goldstein [BG, p. 836]). Theorems of this type are known for other fixed bounded potentials, and the outline of the proof is that of Remling [R98] (Section 7). New, as far as we know, are
the result for the potentials of Theorem 2 and the estimate for barriers with unknown values (Proposition 9). We do not know of an earlier theorem of this kind for the Moebius potential or for another potential supported on the squarefree numbers.
Known before for the Moebius potential were the absence of absolutely continuous spectrum (Remling [R, Theorem 1.1], as Bourgain remarks) and \(\limsup\frac1n\log^+|\psi_n|>0\) for almost every energy
(Bourgain [B, Theorem 1]; his proof gives more, see the end of Section 4; compare Krueger [Kr, Theorem 4.1]). Section 7 has the comparison with earlier results and the credits, and it says what is already known for the special potential \(\lambda\mu^2\).

Notation. `Z_+ = {1,2,3,...}`, mu = Moebius function, (Delta psi)(n) = psi(n+1)+psi(n-1), |B| = Lebesgue measure of B.
With an index, \(\delta_n\) is the unit vector at the place \(n\); without an index, \(\delta\) is a positive number. The letter \(z\) is a complex number in the proofs of Lemmas 5 and 8,
\(z_n\) and \(z_i\) are vectors in the proofs of Lemmas 7 and 8a, and \(z=4m\) in the proof of Lemma 11.
In the Claim in the proof of Proposition 9 and in its proof \(\zeta_i(k)\) and \(\zeta_i^0(k)\) are the images of the constant 1, while \(\zeta(n)\) is formed from a solution \(\psi\).
The letter \(k\) is the quasi-momentum in Section 3 and the index of the scales in Section 4; \(J\) is a matrix in the proofs of Lemmas 7 and 8a and a number of points in the proof of Proposition 10; \(B\) is an exponent in Section 4 and a Borel set elsewhere.

---------------------------------------------------------------------------------------------------

## 1. Results

Let \(\lambda\neq 0\) be real and let \(H=\Delta+\lambda\mu\) on \(\ell^2(\mathbb Z_+)\) with \(\psi(0)=0\) (this is the operator (1.0) of
Bourgain's paper). For \(t\in\mathbb R\) put
\[ H_t = H+t\,\langle\delta_1,\cdot\rangle\delta_1 . \]
\(H_t\) is the operator \(\Delta+\lambda\mu\) with the boundary condition \(\psi(0)=t\,\psi(1)\); so "almost every \(t\)" is the same as
"almost every boundary condition \(\psi(0)\cos\theta=\psi(1)\sin\theta\)".
Pure point spectrum means: \(\ell^2(\mathbb Z_+)\) has an orthonormal basis of eigenvectors of \(H_t\).

**Theorem 1.** *Let \(\lambda\ne0\). There is a set \(\mathcal T\subset\mathbb R\) of full Lebesgue measure such that for every \(t\in\mathcal T\): \(H_t\) has pure point
spectrum; its eigenvalues are dense in \([-2,2]\); and for every eigenfunction \(u\) of \(H_t\) there is \(\kappa>0\) such that*
\[ |u(n)|\le \exp\bigl(-n\,e^{-(\log n)^{1-\kappa}}\bigr)\qquad\text{for all large } n. \tag{1.1}\]
*In particular \(u(n)=O_\varepsilon(\exp(-n^{1-\varepsilon}))\) for every \(\varepsilon>0\).*

No unproved hypothesis is used. The proof uses only *where* \(\mu\) vanishes, not its signs:

**Theorem 2.** *Theorem 1 holds with \(\lambda\mu\) replaced by any function \(V:\mathbb Z_+\to\mathbb R\) such that \(V(n)=0\) if \(n\) is not
squarefree and \(c_0\le|V(n)|\le C_0\) if \(n\) is squarefree, where \(0<c_0\le C_0\) are constants.*

(Examples: \(\lambda\mu\), \(\lambda\mu^2\), \(\mu^2(n)g(n)\) with an arbitrary real function \(g\), \(c_0\le|g|\le C_0\).)

**Proposition 3** (one cannot have "every" in place of "almost every"). *For a dense \(G_\delta\) set of \(t\in\mathbb R\) the spectrum of
\(H_t\) (for \(V=\lambda\mu\), and more generally for every \(V\) of Theorem 2) in \((-2,2)\) is purely singular continuous, and \((-2,2)\) is contained in it.*

Theorem 2 is a consequence of the following deterministic criterion.

**Pattern condition (P).** Let \(V:\mathbb Z_+\to\mathbb R\), \(|V|\le C_0\), and \(c_0>0\). We say that \(V\) satisfies (P) if there are
arbitrarily large integers \(K\ge 4\) for which there is \(\Lambda=\Lambda_K\geq 2\) with the following property: for all \(m\ge1\) and all
integers \(N\ge \exp(\Lambda^m)\) there is a set \(X\) of at least \(N\exp(-\Lambda^m)\) integers \(x\ge0\) such that the intervals \(\{x+1,\dots,x+K^m\}\), \(x\in X\), are contained in
\([1,N]\) and pairwise disjoint, and every \(x\in X\) satisfies
\[ V(x+j)=0\ \text{ for } j\in\{1,\dots,K^m\}\setminus\{K,K^2,\dots,K^m\},\qquad |V(x+K^i)|\ge c_0\ \text{ for } 1\le i\le m \tag{1.2}\]
(so \(c_0\le C_0\)).

**Theorem 4.** *Let \(V\) satisfy (P), \(H_t=\Delta+V+t\langle\delta_1,\cdot\rangle\delta_1\). Then for almost every \(t\) the operator \(H_t\) has pure
point spectrum, and for every eigenfunction \(u\) there is \(\kappa=\kappa(t,u)>0\) with (1.1). Moreover, for almost every \(E\in\mathbb R\) there is \(\kappa>0\) such that the solution
\(\psi_E\) of \(\Delta\psi+V\psi=E\psi\), \(\psi(0)=0\), \(\psi(1)=1\), satisfies for all large \(n\)*
\[ \log\bigl(|\psi_E(n)|^2+|\psi_E(n+1)|^2\bigr)^{1/2}\ \ge\ n\,e^{-(\log n)^{1-\kappa}} . \tag{1.3}\]

The idea of the proof: (a) an identity of Carmona type shows that the Dirichlet solution can lose a factor \(\delta\) between two places only for a
set of energies of measure \(O(\delta^2)\) (Lemma 5); so for a.e. energy it is monotone up to powers of \(n\) (Lemma 6). (b) A stretch of
zeros with isolated non-zero places at \(K,K^2,\dots,K^m\) is a barrier for all energies in a compact interval that avoids \(\pm2\), outside a set
of measure \(e^{-cm}\), *whatever the values at the isolated places are*, as long as their modulus is in \([c_0,C_0]\) (Proposition 9). (c) By the Chinese remainder theorem such stretches are frequent in \(\mu\)
(Lemma 11). (d) Hence the bad set of energies at the scale \(N_k=\lceil\exp(k^B)\rceil\) has summable measure, and Borel-Cantelli gives
growth at *all* scales for a.e. energy.

Earlier results of the same type and the credits for the methods are in Section 7.

---------------------------------------------------------------------------------------------------

## 2. Preliminaries

Throughout \(V:\mathbb Z_+\to\mathbb R\), \(|V|\le C_0\). For real \(E\) consider the equation
\[ \psi(n+1)+\psi(n-1)+V(n)\psi(n)=E\psi(n),\qquad n\ge1, \tag{2.1}\]
for functions \(\psi\) on \(\{0,1,2,\dots\}\). Put \(\Psi(n)=(\psi(n+1),\psi(n))^T\), \(n\ge0\). Then \(\Psi(n)=A_n(E)\Psi(n-1)\) for \(n\ge1\), with
\[ A_n(E)=\begin{pmatrix}E-V(n)&-1\\1&0\end{pmatrix}\in SL(2,\mathbb R),\qquad \|A_n(E)^{\pm1}\|\le M_E:=1+|E|+C_0 .\]
Let \(\psi_E\) be the solution with \(\psi_E(0)=0,\psi_E(1)=1\), \(\Psi_E\) the corresponding vector, and
\(R_E(n)=|\Psi_E(n)|=(\psi_E(n)^2+\psi_E(n+1)^2)^{1/2}>0\); \(R_E(0)=1\).

**Lemma 5 (Carmona's identity).** *For \(1\le a\le b\):* \(\displaystyle\int_{\mathbb R}\frac{\psi_E(a)^2}{R_E(b)^2}\,dE=\pi\).
*Consequently, for all \(0\le a<b\) and \(\delta>0\),*
\[ \bigl|\{E\in\mathbb R:\ R_E(b)\le\delta R_E(a)\}\bigr|\le 2\pi\delta^2. \tag{2.2}\]

The identity is known. It is contained in Simon [S07, Theorem 2.1 and (2.7)], applied to the polynomial \(\psi_E(a)^2\) of degree \(2a-2\le2b-2\) in \(E\); he presents his theorem as an analogue of Carmona's formula [C, Lemma II.2] for Jacobi matrices.
See also Last and Simon [LS99, (3.12), (3.13)]. Here is a short proof.

*Proof.* Let \(H_{[1,b]}\) be the restriction of \(\Delta+V\) to \(\{1,\dots,b\}\) (a \(b\times b\) Jacobi matrix with off-diagonal entries 1) and
\(D=H_{[1,b]}-i\,\delta_b\delta_b^T\). Expanding determinants, \(\det(E-H_{[1,n]})=\psi_E(n+1)\) for \(n\ge 0\), and hence
\(\det(E-D)=\psi_E(b+1)+i\psi_E(b)\). For real \(E\) this has modulus \(R_E(b)>0\). By Cramer's rule
\(X:=(E-D)^{-1}\) has \(|X_{ab}|=|\det(E-H_{[1,a-1]})|/|\det(E-D)|=|\psi_E(a)|/R_E(b)\) (the off-diagonal entries are 1 and the
determinant of the empty matrix is 1). Moreover \(X-X^*=X\,[(E-D)^*-(E-D)]\,X^*=X(D-D^*)X^*=-2i\,X\delta_b\delta_b^TX^*\), so
\[-\operatorname{Im}X_{aa}=|X_{ab}|^2=\psi_E(a)^2/R_E(b)^2 .\]
If \(Dv=zv\), \(v\ne0\), then \(\operatorname{Im}z\,|v|^2=-|v(b)|^2\le0\), and \(v(b)=0\) is impossible (it would give \(H_{[1,b]}v=zv\), \(v(b)=0\), and then \(v=0\) by
the recursion). So \(F(z)=((z-D)^{-1})_{aa}\) is analytic in a neighbourhood of \(\{\operatorname{Im}z\ge0\}\) and \(F(z)=1/z+O(|z|^{-2})\) at infinity. By Cauchy's
theorem \(\int_{-W}^{W}F(E)\,dE=-\int_{\text{upper half circle from }W\text{ to }-W}F(z)\,dz\to-i\pi\) as \(W\to\infty\). Taking imaginary parts gives the identity (the integrand
\(-\operatorname{Im}F\) is non-negative, so the integral converges absolutely). For (2.2) let first \(a\ge1\), \(a+1\le b\): add the identities for \(a\) and
\(a+1\): \(\int R_E(a)^2/R_E(b)^2\,dE=2\pi\), and use Chebyshev's inequality. For \(a=0\): \(R_E(0)^2=1=\psi_E(1)^2\) and \(b\geq 1\), so
the integral is \(\pi\). \(\square\)

**Lemma 6 (monotone up to powers).** *For almost every \(E\in\mathbb R\) there is \(c_E\in(0,1]\) such that*
\[ R_E(b)\ge c_E\,b^{-2}R_E(a)\qquad\text{for all } 0\le a<b. \tag{2.3}\]

*Proof.* By (2.2) with \(\delta=b^{-2}\) the sum over all pairs \(0\le a<b\) of the measures of \(\{R_E(b)\le b^{-2}R_E(a)\}\) is at most
\(\sum_{b\ge1}b\cdot2\pi b^{-4}<\infty\). By Borel-Cantelli, for a.e. \(E\) only finitely many pairs violate \(R_E(b)>b^{-2}R_E(a)\); as all
\(R_E(n)>0\), a constant \(c_E\) takes care of them. \(\square\)

**Lemma 7 (decaying solution).** *Let \(E\) be such that (2.3) holds and \(R_E(n)\ge\exp(n^{1/2})\) for all large \(n\). Then (2.1) has a solution
\(u_E\not\equiv0\) with*
\[ |u_E(n)|+|u_E(n+1)|\le C_E\,\frac{n^{15}}{R_E(n)}\qquad(n\ge1), \tag{2.4}\]
*and every solution of (2.1) which is not a multiple of \(u_E\) satisfies \(|\Psi(n)|\ge c R_E(n)\) for all large \(n\), with some \(c>0\).*

*Proof.* Let \(J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\), so \(\det(w,Jw)=|w|^2\) for \(w\in\mathbb R^2\). Put \(w_n=\Psi_E(n)\), and let \(z_n\) be the vector of the solution with
\(z_0=Jw_0\). Since \(\det A_n=1\), \(\det(w_n,z_n)=1\), so \(z_n=\alpha_nw_n+|w_n|^{-2}Jw_n\) with \(\alpha_n\in\mathbb R\), \(\alpha_0=0\). From
\(z_n=A_nz_{n-1}=\alpha_{n-1}w_n+|w_{n-1}|^{-2}A_nJw_{n-1}\), taking the inner product with \(w_n\),
\[ |\alpha_n-\alpha_{n-1}|=\frac{|\langle A_nJw_{n-1},w_n\rangle|}{|w_{n-1}|^2|w_n|^2}\le\frac{M_E}{R_E(n-1)R_E(n)} . \tag{2.5}\]
By the growth hypothesis \(\alpha_n\) converges, to \(\alpha\) say. Let \(U_n=z_n-\alpha w_n\); this is the vector of a solution \(u_E\), \(\det(w_n,U_n)=1\), so \(u_E\not\equiv0\), and
\(|U_n|\le R_E(n)\sum_{j>n}M_E/(R_E(j-1)R_E(j))+1/R_E(n)\). For \(n<j\le n^3\) we have by (2.3) (used for the pairs \((n,j-1)\), \((n,j)\); trivially for \(j-1=n\))
\(R_E(j-1)R_E(j)\ge c_E^2j^{-4}R_E(n)^2\); these \(j\) contribute at most \(c_E^{-2}n^{3}n^{12}R_E(n)^{-2}\) to \(\sum_{j>n}1/(R_E(j-1)R_E(j))\). For \(j>n^3\) and \(n\) large,
\(R_E(j-1)R_E(j)\ge\exp(2(j-1)^{1/2})\), while \(R_E(n)^2\le M_E^{2n}\le\exp(2j^{1/3}\log M_E)\); so these \(j\) contribute at most
\(R_E(n)^{-2}\sum_{j}\exp(2j^{1/3}\log M_E-2(j-1)^{1/2})\le C_E'R_E(n)^{-2}\). Together \(|U_n|\le C_En^{15}/R_E(n)\) for large \(n\), and for all \(n\ge1\) after
increasing \(C_E\). Every solution is a combination \(c_1w_n+c_2U_n\); if \(c_1\ne0\) its norm is \(\ge|c_1|R_E(n)-|c_2||U_n|\ge\frac12|c_1|R_E(n)\) for large \(n\), because
\(R_E(n)\to\infty\) and \(U_n\to0\). \(\square\)

**Lemma 8 (from a.e. energy to a.e. boundary condition).** *Suppose that there is a Borel set \(\mathcal N\subset\mathbb R\) with \(|\mathcal N|=0\) such that every
\(E\notin\mathcal N\) satisfies the hypotheses of Lemma 7. Then for almost every \(t\in\mathbb R\) the operator \(H_t=\Delta+V+t\langle\delta_1,\cdot\rangle\delta_1\)
has pure point spectrum, all its eigenvalues are outside \(\mathcal N\), and the eigenfunction for the eigenvalue \(E\) is a multiple of the restriction of \(u_E\) to \(\mathbb Z_+\).*

*Proof.* Let \(\rho_t\) be the spectral measure of \(H_t\) and \(\delta_1\). Spectral averaging says \(\int_{\mathbb R}\rho_t(B)\,dt=|B|\) for every Borel set \(B\)
([S, Theorem 1.8] with \(f=1_B\); that section of the survey assumes that the unperturbed operator is \(\ge0\), so apply it to \(H_0+2+C_0\); only the case \(|B|=0\) is used below). Here is a direct proof. We have \(F_t(z):=\langle\delta_1,(H_t-z)^{-1}\delta_1\rangle=1/(t+1/F_0(z))\),
so \(\int_{\mathbb R}\operatorname{Im}F_t(z)\,dt=\pi\) for every \(z\) in the upper half plane. So \(\int_{\mathbb R}\rho_t\,dt\) has the same Poisson integrals as Lebesgue measure and is equal to it.
Hence \(\rho_t(\mathcal N)=0\) for a.e. \(t\). Fix such a \(t\). Let \(\varphi(\cdot,E)\) be the solution of the eigenvalue equation of
\(H_t\) with \(\varphi(0)=0\), \(\varphi(1)=1\). As functions of \(E\) the \(\varphi(n,E)\) are polynomials and \(\varphi(n,H_t)\delta_1=\delta_n\) (induction), so
\(\int\varphi(n,E)^2d\rho_t(E)=1\) for \(n\ge1\). Hence \(\sum_nn^{-2}\varphi(n,E)^2<\infty\) and \(|\varphi(n,E)|\le C(E)\,n\) for \(\rho_t\)-a.e. \(E\). Now redefine \(\varphi(0):=t\);
then \(\varphi(\cdot,E)\) solves (2.1) for all \(n\ge1\) (at \(n=1\) the term \(t\varphi(1)\) of \(H_t\) is \(\varphi(0)\)). For \(E\notin\mathcal N\), a polynomially bounded
solution of (2.1) is a multiple of \(u_E\) by Lemma 7 (as \(R_E(n)\geq\exp(n^{1/2})\)), hence is in \(\ell^2\). So \(\rho_t\)-almost every \(E\) is an eigenvalue of
\(H_t\). There are at most countably many eigenvalues, so \(\rho_t\) is a pure point measure, and as \(\delta_1\) is cyclic for \(H_t\), the spectrum is pure
point. If \(E\) is an eigenvalue, the eigenfunction does not vanish at 1, so \(\rho_t(\{E\})>0\) and \(E\notin\mathcal N\); the eigenfunction is (with the value
at 0 redefined as before) an \(\ell^2\) solution of (2.1), hence a multiple of \(u_E\). \(\square\)

---------------------------------------------------------------------------------------------------

## 3. Barriers

**Lemma 8a (a contracted vector must become small on the way).** *Let \(S_1,\dots,S_m\in SL(2,\mathbb R)\), \(\|S_i\|\le\varkappa\), \(w_0\in\mathbb R^2\setminus\{0\}\), \(w_i=S_iw_{i-1}\), and
\(s=\|S_m\cdots S_1\|\). Let \(0<\delta\le1\) and suppose \(|w_i|\ge\delta|w_0|\) for \(0\le i\le m\). If \(s\ge2/\delta\), then*
\[ \frac{|w_m|}{|w_0|}\ge\frac{s\,\delta^2}{2(1+m\varkappa)} . \]

*Proof.* We may assume \(|w_0|=1\). With \(z_0=Jw_0\), \(z_i=S_iz_{i-1}\) we have as in the proof of Lemma 7 \(z_i=\alpha_iw_i+|w_i|^{-2}Jw_i\), \(\alpha_0=0\),
\(|\alpha_i-\alpha_{i-1}|\le\varkappa/(|w_{i-1}||w_i|)\le\varkappa\delta^{-2}\). As \(w_0,z_0\) are orthonormal,
\(s\le|w_m|+|z_m|\le|w_m|(1+m\varkappa\delta^{-2})+|w_m|^{-1}\le|w_m|(1+m\varkappa)\delta^{-2}+\delta^{-1}\), and \(\delta^{-1}\le s/2\). \(\square\)

(Added on 31 December 2026: the hypothesis \(s\ge2/\delta\) is superfluous, because \(|w_m|\ge\delta\) gives \(|w_m|^{-1}\le\delta^{-2}|w_m|\), hence always \(|w_m|/|w_0|\ge s\delta^2/(2+m\varkappa)\). This is Lemma 4.1 of the paper named at the beginning, and the second text uses it in this form.)

**Proposition 9 (barriers).** *Let \(0<c_0\le C_0\) and let \(I\subset\mathbb R\setminus\{-2,2\}\) be a compact interval. There are \(K_0\ge4\), \(c>0\) and \(m_0\), depending only on \(c_0,C_0,I\),
with the following property for every integer \(K\ge K_0\). Let \(|V|\le C_0\), \(m\ge m_0\), and let \(x\ge0\) be an integer such that (1.2) holds. Then there is a Borel set
\(\mathcal B\subset I\) with \(|\mathcal B|\le e^{-cm}\) and*
\[ R_E(x+K^m)\ge e^{cm}R_E(x)\qquad\text{for all }E\in I\setminus\mathcal B. \]

*The constants depend only on \(c_0,C_0,I\), not on \(x\), nor on the values \(V(x+K^i)\), nor on \(V\) outside \(\{x+1,\dots,x+K^m\}\).*

*Proof, case A: \(I\subset\{|E|>2\}\).* Let \(\kappa_0=\min_{E\in I}\operatorname{arccosh}(|E|/2)>0\), \(M=1+\max_I|E|+C_0\). Put \(a'=x+K^{m-1}\), \(L=K^m-K^{m-1}-1\), \(b'=a'+L=x+K^m-1\). By (1.2)
\(V=0\) on \(\{a'+1,\dots,b'\}\), so \(\Psi_E(a'+i)=S\Psi_E(a'+i-1)\), \(1\le i\le L\), with \(S=\begin{pmatrix}E&-1\\1&0\end{pmatrix}\), and \(\|S^L\|\ge e^{\kappa_0L}\) because \(S\) has an eigenvalue
of modulus \(\exp(\operatorname{arccosh}(|E|/2))\). Let \(\delta=e^{-\kappa_0L/4}\) and let \(\mathcal B\) be the union of the sets \(\{E\in I:R_E(a'+i)\le\delta R_E(a')\}\), \(1\le i\le L\), and
\(\{E\in I:R_E(a')\le e^{-\kappa_0L/16}R_E(x)\}\). By (2.2) \(|\mathcal B|\le2\pi Le^{-\kappa_0L/2}+2\pi e^{-\kappa_0L/8}\). For \(E\in I\setminus\mathcal B\), since \(\|S^L\|\ge e^{\kappa_0L}\ge2/\delta\) for \(L\) large, Lemma 8a (with \(m\) replaced by \(L\)) gives
\(R_E(b')\ge e^{\kappa_0L/2}R_E(a')/(2(1+LM))\), if \(L\) is large enough, and so \(R_E(x+K^m)\ge M^{-1}R_E(b')\ge e^{\kappa_0L/4}R_E(x)\) for \(L\) large. Since \(L\ge K^m/2 \geq 4^m/2\), both \(|\mathcal B|\le e^{-m}\)
and \(R_E(x+K^m)\ge e^mR_E(x)\) hold for \(m\ge m_0\). So case A holds with \(c=1\), \(K_0=4\), and the lower bound \(c_0\) is not used there.

*Case B: \(I\subset(-2,2)\).* Write \(E=2\cos k\), \(k\in[k_1,k_2]\subset(0,\pi)\). Fix \(r\in(0,1)\) with \(k_2+r<\pi\), and let \(\sigma>0\) be the minimum of \(\sin k\) on
\([k_1,k_2+r]\).

*Step 1: coordinates.* For a real solution \(\psi\) of (2.1) put \(\zeta(n)=\psi(n+1)-e^{-ik}\psi(n)\in\mathbb C\), \(n\ge0\). Then \(\operatorname{Im}(e^{ik}\zeta(n-1))=\operatorname{Im}(e^{ik}\psi(n)-\psi(n-1))=\sin k\,\psi(n)\), and
\(\zeta(n)=(e^{ik}-V(n))\psi(n)-\psi(n-1)=e^{ik}\zeta(n-1)-V(n)\psi(n)\), so
\[ \zeta(n)=U_{V(n)/\sin k}\bigl(e^{ik}\zeta(n-1)\bigr),\qquad U_v(\xi):=\xi-v\operatorname{Im}\xi\quad(\xi\in\mathbb C). \tag{3.1}\]
As real linear maps of \(\mathbb C=\mathbb R^2\) both \(U_v\) and multiplication by \(e^{ik}\) are in \(SL(2,\mathbb R)\), and \(\|U_v^{\pm1}\|\le1+|v|\). Since
\(|\zeta(n)|^2=\psi(n)^2+\psi(n+1)^2-2\cos k\,\psi(n)\psi(n+1)\),
\[ \tau R(n)\le|\zeta(n)|\le\sqrt2R(n),\qquad R(n)^2=\psi(n)^2+\psi(n+1)^2,\quad \tau:=\min_{[k_1,k_2]}(1-|\cos k|)^{1/2}>0. \tag{3.2}\]
Let (1.2) hold. Put \(g_1=K\), \(g_i=K^i-K^{i-1}\) for \(2\le i\le m\), and \(v_i(k)=V(x+K^i)/\sin k\). By (3.1) and (1.2), for every real solution \(\psi\) of (2.1)
\[ \zeta(x+K^i)=S_i(k)\zeta(x+K^{i-1})\ (2\le i\le m),\quad \zeta(x+K)=S_1(k)\zeta(x),\qquad S_i(k)\xi:=U_{v_i(k)}(e^{ig_ik}\xi). \tag{3.3}\]
On \([k_1,k_2+r]\): \(c_0\le|v_i|\le v^*:=C_0/\sigma\), \(|v_i'|\le D_*:=C_0/\sigma^2\), \(\|S_i^{\pm1}\|\le\varkappa:=1+v^*\).

*Step 2: averaging.* For \(v\in\mathbb R\) let \(\Phi(v)=\frac1{2\pi}\int_0^{2\pi}|U_v(e^{i\varphi})|^{-1}d\varphi\). The map \(\varphi\mapsto\arg U_v(e^{i\varphi})\) is a diffeomorphism of the circle with
derivative \(|U_v(e^{i\varphi})|^{-2}\) (as \(\det U_v=1\)), so \(\frac1{2\pi}\int_0^{2\pi}|U_v(e^{i\varphi})|^{-2}d\varphi=1\); by the Cauchy-Schwarz inequality \(\Phi(v)\le1\), with equality only if
\(|U_v(e^{i\varphi})|^2=1-v\sin2\varphi+v^2\sin^2\varphi\) is constant, i.e. \(v=0\). As \(\Phi\) is continuous, \(q_0:=\max\{\Phi(v):c_0\le|v|\le v^*\}<1\). Put \(q=(1+q_0)/2\).

*Claim.* There is \(K_0\) depending only on \(c_0,v^*,D_*,r\) such that for \(K\ge K_0\), for all \(m\ge1\) and all values \(c_0\le|V(x+K^i)|\le C_0\), the functions \(\zeta_0(k)=1\), \(\zeta_i(k)=S_i(k)\zeta_{i-1}(k)\) satisfy
\[ \int_{k_1}^{k_2}|\zeta_m(k)|^{-1}dk\le\pi q^m. \tag{3.4}\]

*Proof of the claim.* (i) Let \(D_i=\sup_{[k_1,k_2+r]}|\zeta_i'|/|\zeta_i|\) (\('=d/dk\)). Differentiating \(\zeta_i=U_{v_i}(e^{ig_ik}\zeta_{i-1})\),
\(|\zeta_i'|\le D_*|\zeta_{i-1}|+\varkappa(g_i|\zeta_{i-1}|+|\zeta_{i-1}'|)\), and \(|\zeta_i|\ge|\zeta_{i-1}|/\varkappa\); so \(D_i\le\varkappa D_*+\varkappa^2(g_i+D_{i-1})\), \(D_0=0\). Since \(g_i\ge K^i/2\) and \(g_{i-1}\le K^{i-1}\le(2/K)g_i\),
induction gives \(D_i\le3\varkappa^2g_i\), as soon as \(K\ge\max(2D_*,6\varkappa^2)\): indeed then \(\varkappa D_*\le\varkappa^2g_i\) and \(\varkappa^2D_{i-1}\le3\varkappa^4(2/K)g_i\le\varkappa^2g_i\).

(ii) Let \(1\le i\le m\) and let \(I'=[k',k'+2\pi/g_i]\subset[k_1,k_2+r]\). For \(k\in I'\), \(\zeta_{i-1}(k)=\zeta_{i-1}(k')(1+\eta(k))\) with
\(|\eta(k)|\le\exp(D_{i-1}2\pi/g_i)-1\le\exp(12\pi\varkappa^2/K)-1=:\eta_1\) (for \(i=1\), \(\eta=0\)) (the function \(\zeta_{i-1}\) has no zeros and \(|\zeta_{i-1}'/\zeta_{i-1}|\le D_{i-1}\), so \(\zeta_{i-1}(k)=\zeta_{i-1}(k')e^w\) with
\(|w|\le D_{i-1}|k-k'|\), and \(|e^w-1|\le e^{|w|}-1\)), and \(|v_i(k)-v_i(k')|\le2\pi D_*/g_i\le4\pi D_*/K=:\eta_2\). Let
\(\zeta_i^0(k)=U_{v_i(k')}(e^{ig_ik}\zeta_{i-1}(k'))\). Then \(|\zeta_i(k)-\zeta^0_i(k)|\le\eta_3|\zeta_{i-1}(k')|\) with \(\eta_3=\eta_2(1+\eta_1)+\varkappa\eta_1\), and \(|\zeta_i^0(k)|\ge|\zeta_{i-1}(k')|/\varkappa\), hence
\(|\zeta_i(k)|\ge(1-\varkappa\eta_3)|\zeta_i^0(k)|\). While \(k\) runs through \(I'\), \(e^{ig_ik}\) runs exactly once through the unit circle; therefore
\(\int_{I'}|\zeta_i^0|^{-1}dk=|I'|\,|\zeta_{i-1}(k')|^{-1}\Phi(v_i(k'))\le q_0(1+\eta_1)\int_{I'}|\zeta_{i-1}|^{-1}dk\). Altogether
\[ \int_{I'}|\zeta_i|^{-1}dk\le\frac{(1+\eta_1)q_0}{1-\varkappa\eta_3}\int_{I'}|\zeta_{i-1}|^{-1}dk\le q\int_{I'}|\zeta_{i-1}|^{-1}dk \tag{3.5}\]
if \(K\ge K_0\), since \(\eta_1,\eta_2,\eta_3\to0\) as \(K\to\infty\).

(iii) Put \(\beta_m=k_2\), \(\beta_{i-1}=\beta_i+2\pi/g_i\). Then \(\beta_0\le k_2+\sum_{i\ge1}4\pi K^{-i}\le k_2+8\pi/K\le k_2+r\) if \(K\ge8\pi/r\). Covering \([k_1,\beta_i]\) by consecutive intervals of
length \(2\pi/g_i\) starting at \(k_1\) (their union is contained in \([k_1,\beta_{i-1}]\)) we get from (3.5) \(\int_{k_1}^{\beta_i}|\zeta_i|^{-1}\le q\int_{k_1}^{\beta_{i-1}}|\zeta_{i-1}|^{-1}\), and (3.4) follows by
iteration, since \(\beta_0-k_1\le\pi\). \(\square\) (claim)

*Step 3: conclusion.* Let \(K\ge K_0\) and \(s=q^{-m/2}\). Let \(\mathcal B_1\subset I\) be the set of \(E=2\cos k\) with \(|\zeta_m(k)|<s\). By (3.4) and \(|dE/dk|\le2\), \(|\mathcal B_1|\le2\pi sq^m=2\pi q^{m/2}\). For
\(E\in I\setminus\mathcal B_1\) we have \(\|S_m(k)\cdots S_1(k)\|\ge|\zeta_m(k)|\ge s\). Let \(\delta=s^{-1/4}=q^{m/8}\) and
\[ \mathcal B_2=\bigcup_{i=1}^m\{E\in I:R_E(x+K^i)\le(\sqrt2/\tau)\,\delta\,R_E(x)\},\qquad|\mathcal B_2|\le 4\pi m\tau^{-2}q^{m/4}\ \text{ by (2.2)}. \]
Let \(E\in I\setminus(\mathcal B_1\cup\mathcal B_2)\), and let \(w_0=\zeta(x)\), \(w_i=\zeta(x+K^i)\) for the solution \(\psi_E\). By (3.2) \(|w_i|\ge\tau R_E(x+K^i)\ge\sqrt2\delta R_E(x)\ge\delta|w_0|\) for \(1\le i\le m\). Let
\(s'=\|S_m(k)\cdots S_1(k)\|\ge s\). For \(m\) large \(s'\ge s\ge2s^{1/4}=2/\delta\), so Lemma 8a gives \(|w_m|\ge s'\delta^2|w_0|/(2(1+m\varkappa))\ge s^{1/2}|w_0|/(2(1+m\varkappa))\), and by (3.2) again \(R_E(x+K^m)\ge\frac{\tau}{\sqrt2}\frac{q^{-m/4}}{2(1+m\varkappa)}R_E(x)\). With \(c=\frac16\log(1/q)\) both
\(|\mathcal B_1\cup\mathcal B_2|\le e^{-cm}\) and \(R_E(x+K^m)\ge e^{cm}R_E(x)\) hold for \(m\ge m_0\). \(\square\)

**Remark.** The set \(\mathcal B\) depends on \(V\) also to the left of \(x\), but its measure is bounded independently of it. This is the point where (2.2) replaces independence.

**Proposition 10 (one scale).** *Let \(V\) satisfy (P) and let \(I\subset\mathbb R\setminus\{-2,2\}\) be a compact interval. There are \(\Lambda\ge2\), \(c>0\), \(m_1\) such that for all \(m\ge m_1\)
and all \(N\ge\exp(\Lambda^m)\)*
\[ \bigl|\{E\in I:\ \log R_E(N)<N\exp(-\Lambda^m)\}\bigr|\le e^{-cm/3}. \]

*Proof.* We apply Proposition 9 with the constants \(c_0,C_0\) of (P). Choose \(K\ge K_0\) as in (P), \(\Lambda=\Lambda_K\), and \(c\) from Proposition 9. Let \(m\ge m_0\), \(N\ge\exp(\Lambda^m)\), and let \(x_1<\dots<x_J\), \(J\ge N\exp(-\Lambda^m)\), be the points from (P). Put
\(b_0=0\), \(b_j=x_j+K^m\) \((1\le j\le J)\), \(x_{J+1}=N\); then \(b_j\le x_{j+1}\) for \(0\le j\le J\). Let
\[ X_j=\log\frac{R_E(b_j)}{R_E(x_j)}\ (1\le j\le J),\qquad Y_j=\log\frac{R_E(x_{j+1})}{R_E(b_j)}\ (0\le j\le J),\qquad \log R_E(N)=\sum_{j=1}^JX_j+\sum_{j=0}^JY_j . \]
Let \(y_0=cm/4\) and write \((y)^-=\max(-y,0)\). By (2.2), \(|\{E:X_j\le-y\}|\le2\pi e^{-2y}\) and \(|\{E:Y_j\le-y\}|\le2\pi e^{-2y}\) for \(y>0\) (if \(b_j=x_{j+1}\), \(Y_j=0\)). Hence
\[ \int_{\mathbb R}(X_j+y_0)^-dE=\int_0^\infty|\{X_j<-y_0-y\}|dy\le\pi e^{-2y_0},\qquad\int_{\mathbb R}(Y_j+y_0)^-dE\le\pi e^{-2y_0}. \]
Let \(\mathcal B_j\subset I\) be the exceptional set of Proposition 9 for \(x=x_j\), \(|\mathcal B_j|\le e^{-cm}\). On \(I\) we have \(X_j\ge cm-(cm+y_0)1_{\mathcal B_j}-(X_j+y_0)^-\) (for \(E\in\mathcal B_j\) because \(X_j\ge-y_0-(X_j+y_0)^-\)), and
\(Y_j\ge-y_0-(Y_j+y_0)^-\). So on \(I\)
\[ \log R_E(N)\ge Jcm-(J+1)y_0-G(E)\ge\tfrac12Jcm-G(E),\quad G=\sum_{j=1}^J\bigl[\tfrac54cm1_{\mathcal B_j}+(X_j+y_0)^-\bigr]+\sum_{j=0}^J(Y_j+y_0)^-, \]
\(\int_IG\,dE\le J\bigl(\tfrac54cm\,e^{-cm}+3\pi e^{-cm/2}\bigr)\). By Chebyshev, \(G\le\frac14Jcm\) on \(I\) outside a set of measure at most \(5e^{-cm}+12\pi e^{-cm/2}/(cm)\le e^{-cm/3}\) (for \(m\ge m_1\)), and there
\(\log R_E(N)\ge\frac14Jcm\ge J\ge N\exp(-\Lambda^m)\), if also \(m_1\ge\max(m_0,4/c)\). \(\square\)

---------------------------------------------------------------------------------------------------

## 4. Proof of Theorem 4

Let \(V\) satisfy (P), let \(I\subset\mathbb R\setminus\{-2,2\}\) be a compact interval, and \(\Lambda,c,m_1\) as in Proposition 10. For \(k\ge1\) let
\[ m_k=\Bigl\lceil\frac6c\log(k+1)\Bigr\rceil,\qquad B=\frac6c\log\Lambda+2,\qquad N_k=\lceil\exp(k^B)\rceil . \]
Then \(e^{-cm_k/3}\le(k+1)^{-2}\) and \(\Lambda^{m_k}\le\Lambda(k+1)^{B-2}\le k^{B-1}\) for \(k\ge k_0\); so \(N_k\ge\exp(\Lambda^{m_k})\) and \(m_k\ge m_1\) for \(k\ge k_0\) (increase \(k_0\) if necessary). By Proposition 10 and Borel-Cantelli, for a.e.
\(E\in I\)
\[ \log R_E(N_k)\ge N_k\exp(-k^{B-1})\qquad\text{for all large }k. \tag{4.1}\]
Let \(E\in I\) satisfy (4.1) and (2.3), and let \(N_k\le n<N_{k+1}\), \(k\) large. Then \(k^B\le\log n\) and
\(N_k\ge n\,N_k/N_{k+1}\ge n\exp(k^B-(k+1)^B-1)\ge n\exp(-B2^Bk^{B-1}-1)\), so by (2.3)
\[ \log R_E(n)\ge\log R_E(N_k)-2\log n-\log(1/c_E)\ge n\exp\bigl(-C_B(\log n)^{1-1/B}\bigr)-2\log n-\log(1/c_E). \]
So for every \(\kappa<1/B\), \(\log R_E(n)\ge n\exp(-(\log n)^{1-\kappa})\) for all large \(n\). Since \(\mathbb R\setminus\{-2,2\}\) is a countable union of compact intervals, (1.3) holds for a.e.
\(E\in\mathbb R\) with some \(\kappa=\kappa(E)>0\). In particular a.e. \(E\) satisfies the hypotheses of Lemma 7. (The set of \(E\) that satisfy (2.3) for some \(c_E>0\) and
\(R_E(n)\ge\exp(n^{1/2})\) for all large \(n\) is a Borel set, because the \(R_E(n)\) are continuous in \(E\); let \(\mathcal N\) be the union of its complement and the complement of the Borel set of \(E\) for which (1.3) holds for some rational \(\kappa>0\) and all large \(n\).)
Lemma 8 shows that for a.e. \(t\) the operator \(H_t\) has pure point spectrum, with eigenvalues outside \(\mathcal N\) and eigenfunctions
\(O(n^{15}/R_E(n))\); with (1.3) this gives (1.1) (with a slightly smaller \(\kappa\)). \(\square\)

**Two remarks** (from the second report). (i) On a compact interval \(I\subset\mathbb R\setminus\{-2,2\}\) the exponent \(\kappa\) can be chosen uniformly: with the constant \(B=B(I)\) of the proof, every \(\kappa<1/B\) works
in (1.3) for almost every \(E\in I\), and in (1.1) for almost every \(t\) and all eigenvalues in \(I\). (ii) For \(V=\lambda\mu\), \(\lambda\ne0\), Bourgain's Theorem 1 says that \(\limsup_n\frac1n\log^+|\psi_E(n)|>0\) for almost every
\(E\) [B]. Together with (2.4) this gives, for almost every \(t\), exponential decay of each eigenfunction along a subsequence of \(n\).
(Added on 31 December 2026: by Theorem 2.1 of [`NOTE-EVERY-BOUNDARY-CONDITION.md`](NOTE-EVERY-BOUNDARY-CONDITION.md) this is true for every \(V\) that satisfies (P), without the use of Bourgain's theorem, and not only along a subsequence but for most \(n\le N\) in the logarithmic measure, for arbitrarily large \(N\).
For \(V=\lambda\mu^2\), \(\lambda\ne0\), the decay is exponential along all \(n\), and the limit of \(-\frac1n\log(|u(n)|+|u(n+1)|)\) is the Lyapunov exponent, see Theorem 2.4 there.)
(Added on 31 December 2026: for \(V=\lambda\mu\), \(\lambda\ne0\), the proof of Bourgain's Theorem 1 gives more than the theorem. By [B, (3.15), p. 7] with \(x=1\) and \(y=\ell=n\), where the Green's function has the modulus \(1/|\psi_E(n+1)|\), for every \(\varepsilon>0\) there is \(b_\varepsilon>0\) such that for all large \(n\) one has
\(\log R_E(n)\ge b_\varepsilon n\) for all \(E\) outside a set of measure less than \(\varepsilon\), which may depend on \(n\). For energies in a compact interval that avoids \(\pm2\), Proposition 10 gives a second proof of this, and an explicit rate.)

---------------------------------------------------------------------------------------------------

## 5. The patterns in the Moebius function; proof of Theorems 1, 2 and of Proposition 3

**Lemma 11.** *Let \(V\) be as in Theorem 2. Then \(V\) satisfies (P), for every integer \(K\ge4\), with \(\Lambda_K=9K^3\).*

*Proof.* Let \(K\ge4\), \(m\ge1\), \(A=K^m\), \(\mathcal S=\{K,K^2,\dots,K^m\}\), \(\mathcal Z=\{1,\dots,A\}\setminus\mathcal S\), and let \(z=4m\); note \(A\ge4^m\ge4m=z\). Choose distinct primes \(q_j\) \((j\in\mathcal Z)\), all larger than \(A\); by
Bertrand's postulate there is a prime in \((2^{i-1}A,2^iA]\) for each \(i\ge1\), so we can take the \(q_j\) with \(\prod_jq_j\le\prod_{i=1}^{A}2^iA\le2^{A^2}A^A\leq 2^{2A^2}\). Let
\[ Q=\prod_{p\le z}p^2\ \prod_{j\in\mathcal Z}q_j^2\ \le\ 4^{2z}\,2^{4A^2}=2^{16m+4A^2}\le\exp(K^{3m}), \]
where we used \(\prod_{p\le z}p\le4^z\), and for the last step \((\log 2)(16m+4K^{2m})\le K^{3m}\) for \(K\ge4,m\ge1\) (since \(16m\leq 4K^{m}\le K^{2m}\) and \(5\log2<4\le K^m\)).
By the Chinese remainder theorem there is \(x_*\in\{0,\dots,Q-1\}\) with
\[ x_*\equiv-j\ (\mathrm{mod}\ q_j^2)\ (j\in\mathcal Z),\qquad x_*\equiv0\ (\mathrm{mod}\ p^2)\ (p\le z,\ p\nmid K),\qquad x_*\equiv1\ (\mathrm{mod}\ p^2)\ (p\le z,\ p\mid K). \]
Let \(x\ge0\), \(x\equiv x_*\) mod \(Q\). For \(j\in\mathcal Z\), \(q_j^2\mid x+j\), so \(V(x+j)=0\). For \(1\le i\le m\) the number \(x+K^i\) is not divisible by \(q_j^2\) \((j\in\mathcal Z)\), since \(x+K^i\equiv K^i-j\) and
\(0<|K^i-j|<A<q_j\); and not by \(p^2\) for \(p\le z\): if \(p\nmid K\), \(x+K^i\equiv K^i\not\equiv0\) mod \(p\); if \(p\mid K\), \(x+K^i\equiv1\) mod \(p\).

Let \(N\ge\exp(9^mK^{3m})\). The numbers \(x=x_*+Ql\), \(0\le l<T\), \(T:=\lfloor(N-A-x_*)/Q\rfloor+1\), are exactly those \(x\equiv x_*\), \(x\ge0\) with \(x+A\le N\). For given \(i\) and a prime \(p>z\) different from all \(q_j\) (so \(p\nmid Q\)),
\(p^2\mid x_*+Ql+K^i\) holds for at most \(T/p^2+1\) of these \(l\), and for none if \(p^2>N\). Therefore the number of \(l\) for which some \(x+K^i\) is divisible by the square of a prime (then necessarily of such a prime \(p\)) is at most
\[ m\Bigl(T\sum_{p>z}p^{-2}+\sqrt N\Bigr)\le m\Bigl(\frac Tz+\sqrt N\Bigr)=\frac T4+m\sqrt N . \]
As \(Q\le\exp(K^{3m})\le N^{1/9}\), and \(A\le Q\) (because \(\mathcal Z\ne\emptyset\) and \(q_j>A\)), we have \(2(A+Q)\le4Q\le4N^{1/9}\le N\) and so \(T\ge(N-A)/Q - 1 \ge N/(2Q)\ge\frac12N^{8/9}\ge4m\sqrt N\) (note \(N\ge\exp(9\cdot 64)\) and \(m\le\log N\)). So at least \(T/2\ge N/(4Q)\ge N\exp(-K^{3m}-2)\ge N\exp(-\Lambda_K^m)\)
of the \(l\) give \(x\) for which all \(x+K^i\) are squarefree, i.e. (1.2) holds. The corresponding intervals \(\{x+1,\dots,x+A\}\) are pairwise disjoint because \(Q>A\). \(\square\)

**Proof of Theorem 2.** Theorem 4 and Lemma 11 give everything except the density of the eigenvalues. By Lemma 11, \(V\) vanishes on arbitrarily long intervals \([y_l,y_l+l]\) with \(y_l\to\infty\): for fixed \(m\) the number of \(x\le N\) in (P)
is at least \(N\exp(-\Lambda^m)\), which tends to infinity with \(N\). For \(k\in(0,\pi)\) the
normalised functions \(c_l1_{[y_l,y_l+l]}(n)e^{ikn}\), \(c_l=(l+1)^{-1/2}\), form a Weyl sequence for \(H_t\) and \(2\cos k\). So \([-2,2]\subset\sigma(H_t)\) for every \(t\); if the spectrum is pure point, the eigenvalues are
dense in the spectrum. \(\square\) Theorem 1 is the special case \(V=\lambda\mu\), \(c_0=C_0=|\lambda|\).

**Proof of Proposition 3.** By Theorem 2 there is \(t_0\) such that \(H_{t_0}\) has pure point spectrum; so it has no absolutely continuous spectrum (for \(V=\lambda\mu\) this is also immediate from Remling's theorem [R, Theorem 1.1], as Bourgain remarks).
\([-2,2]\subset\sigma(H_{t_0})\), and \(\delta_1\) is a cyclic unit vector. By del Rio, Makarov and Simon [DMS, Corollary 4.2], for a dense \(G_\delta\) set of \(t\) the operator \(H_t\) has singular continuous spectrum on all of \((-2,2)\) and only
singular continuous spectrum there. (That there are no eigenvalues in the essential spectrum for \(t\) outside a set of first category was proved independently by Gordon [G, Theorem 1]; see also [DMS, p. 60]. The proof above does not use it.) \(\square\)
For \(V=\lambda\mu\) this conclusion, from Remling's theorem and [DMS], is already in an older file of this collection (`source/hunt-2026-12-20/lit/X2.md`, entry P258, 22 December 2026).

---------------------------------------------------------------------------------------------------

## 6. What this does and does not settle

* Theorem 1 gives, for every \(\lambda\ne0\), pure point spectrum with eigenfunctions decaying faster than \(\exp(-n^{1-\varepsilon})\) for almost every boundary condition. By Proposition 3 this cannot be improved to every
  boundary condition. (Added on 31 December 2026: for the potential \(\lambda\mu^2\), \(\lambda\ne0\), "almost every" can be replaced by "every \(t\) outside a set of Hausdorff dimension 0"; see [`NOTE-EVERY-BOUNDARY-CONDITION.md`](NOTE-EVERY-BOUNDARY-CONDITION.md), Theorem 3.3, which is in its second part.)
* **Not settled:** whether the operator (1.0) itself, i.e. the particular boundary condition \(\psi(0)=0\) (\(t=0\)), is localized. The set of exceptional \(t\) has measure zero, but by Proposition 3 it contains a dense \(G_\delta\), so a genericity argument cannot settle \(t=0\); we cannot exclude that the set contains \(0\).
  (Added on 31 December 2026: what is known for every single boundary condition, in particular for \(t=0\), is in [`NOTE-EVERY-BOUNDARY-CONDITION.md`](NOTE-EVERY-BOUNDARY-CONDITION.md). The spectral measure of (1.0) is carried by the union of a set of logarithmic capacity 0 and of the set of energies where the Lyapunov exponent of a limit measure of the potential vanishes;
  this second set has Lebesgue measure 0 and does not depend on \(t\) (Theorem 3.1 there; essentially known). If Chowla's conjecture is true, in the form of Section 2.4 there, the second set is empty (Proposition 3.12 there). For \(\lambda\mu^2\), \(\lambda\ne0\), the spectral measure is carried by a set of Hausdorff dimension 0, without any unproved hypothesis (Theorem 3.3 there).
  Pure point spectrum for \(t=0\) is not proved for either potential. For \(\lambda\mu^2\) the condition \(t=0\) is exceptional in the sense of Proposition 3.16 there; this does not decide whether the spectrum for \(t=0\) is pure point.)
* **Not settled** for \(\lambda\mu\): true exponential decay \(|u(n)|\le e^{-cn}\) for all large \(n\). (Added on 31 December 2026: for almost every \(t\) it is true for most \(n\), in the sense of the remark at the end of Section 4. For \(\lambda\mu^2\) it is true for all large \(n\), and the limit of the rate is the Lyapunov exponent, for every \(t\) outside a set of Hausdorff dimension 0; see [`NOTE-EVERY-BOUNDARY-CONDITION.md`](NOTE-EVERY-BOUNDARY-CONDITION.md), Theorems 2.1 and 3.3.)

---------------------------------------------------------------------------------------------------

## 7. Earlier results and credits

This section was added after the audit. It follows Section 7 of the second report (`AUDIT-ALMOST-EVERY-BOUNDARY-CONDITION-B.md`), which has more details.

**Theorems of the same type.** Pure point spectrum for almost every boundary condition was known for other fixed potentials.

* *Slowly oscillating potentials on the half-line.* Simon and Zhu [SZ, Theorem 4.1] treat \(-d^2/dx^2+\cos(x^\nu)\), \(0<\nu<1\), and energies in \((-1,1)\). They credit the point spectrum to an unpublished result of Kirsch and
  Stolz, stated in [KMP92], and the exponential decay of the eigenfunctions to the thesis of Stolz (1994). Another proof is in Last and Simon [LS98, Theorem 1.1].
* *Potentials that tend to zero.* Remling constructs potentials \(V(x)=O(x^{-c})\), \(c>0\), on the half-line [R97] and \(V(n)=O(n^{-c})\) on \(\mathbb Z_+\) [R98, Theorem 2.1 and p. 201-202] with this property. In [R98] the operator is
  \(\Delta+V\), the spectrum is dense pure point in \([-2,2]\) for almost every value of \(V(1)\), and this is the same as almost every \(t\). Krueger [Kr11, Theorem 1.2] proves the same for \(V(n)=n^{-\gamma}\cos(2\pi n^\rho)\), \(1<\rho<2\),
  \(0<\gamma<(2-\rho)/2\), for almost every \(t\), with eigenfunctions bounded by \(\exp(-n^\varepsilon)\) for some \(\varepsilon>0\) [Kr11, Remark 1.4]; Frank and Larson [FL, Proposition 1.2 (3) and Appendix A] correct the proof of one lemma.
  These papers also say that a dense \(G_\delta\) set of boundary conditions is exceptional, as in Proposition 3 [R98, p. 200], [Kr11, p. 110].
* *High barriers.* The first deterministic examples were found by Gordon [G90]; he and Kirsch, Molchanov and Pastur [KMP92] treat very high and sparse, but not too sparse, barriers (quoted from Last and Simon [LS98, p. 514 and 519]).
  Last and Simon [LS98, Theorem 2.1] treat \(V(j^2)=e^{\beta j}\) for \(j\ge2\), \(V(n)=0\) at all other places, \(\beta>0\), and energies in \([-2,2]\).
* *Families of potentials.* For random potentials and for the doubling map see Kotani [K86], Simon and Wolff [SW] and Damanik and Killip [DK, Corollary 1].

**Methods.** The outline of the proof is that of Remling [R98]: exceptional energies of summable measure, Borel-Cantelli, a growing solution, an \(\ell^2\) solution, spectral averaging, and singular continuous spectrum for a dense \(G_\delta\)
set of boundary conditions; compare Krueger [Kr11]. Remling writes that his strategy is similar in some respects to a proof of Gordon, Molchanov and Tsagani [GMT] (see the introduction of [R97]). Lemma 5 is contained in a theorem of Simon
(see the sentences before its proof). Lemma 7 is an argument of Ruelle; see Last and Simon [LS99, Theorems 8.1 to 8.3]. Lemma 8 is the argument of Simon and Wolff [SW, Theorem 2]; see also [DSS, Corollary 3.2], [DMS, Theorem 5.1], [S] and
[LS98, p. 513 and 520]. Averaging over the phase on stretches where the potential vanishes is used for sparse potentials by Kiselev, Last and Simon [KLS] and by Zlatos [Z]. Criteria for pure point spectrum from rare deterministic barriers,
for almost every boundary condition or coupling, are due to Gordon [G90], Kirsch, Molchanov and Pastur [KMP90], Stolz [St], Kirsch, Molchanov, Pastur and Vainberg [KMPV], and Molchanov and Zheng [MZ, Theorem III]. In the criteria that could be
read, the barriers must be good one by one, and strong compared with the growth of the distances. Proposition 10 uses all barriers of one level and allows that a small proportion of them is bad. A lemma on good blocks with a similar purpose is
Lemma 4 of Bourgain [B]. A result that Gordon, Holt, Laptev and Molchanov announce without proof [GHLM, Theorem 1.5(b) and p. 119] seems to need a similar averaging of losses.

**The potential \(\lambda\mu^2\).** For this potential the frequencies of all patterns are known with a rate. There the method of Simon and Zhu [SZ], Kotani's theorem on potentials with finitely many values ([K89], quoted from
[D, Theorem 9]), the Thouless formula and Lemmas 5 to 8 already give pure point spectrum for almost every boundary condition; a short proof is in Section 5.4 of the second report. That proof does not work for \(\lambda\mu\), because the
frequencies of the sign patterns of \(\mu\) are not known to converge. Sections 3 to 5 are needed because Theorem 2 assumes nothing on the signs and values at the squarefree numbers. (Added on 31 December 2026: stronger results for \(\lambda\mu^2\), with other methods, are in Section 3 of [`NOTE-EVERY-BOUNDARY-CONDITION.md`](NOTE-EVERY-BOUNDARY-CONDITION.md).)

**What was not read.** The second report recommends a comparison with two more papers, which could not be read: Bourgain's paper [B00], whose lemma on good blocks should be compared with Proposition 10, and the
paper of Kirsch, Molchanov, Pastur and Vainberg [KMPV], which contains general criteria (only its abstract was read). So we do not claim that Theorem 4 is new as a criterion. The papers of Gordon (1990) [G90], of Kirsch, Molchanov and
Pastur (1990, 1992) [KMP90], [KMP92] and of Kotani (1986, 1989) [K86], [K89] were seen only in reviews or through quotations in other papers. Gordon's paper of 1994 [G] was read by only one of the two auditors.

## 8. References

* [B] J. Bourgain, *Moebius Schroedinger*, arXiv:1012.5217v1 (23 December 2010); Lecture Notes in Math. 2050 (2012), 143-150. Read completely (TeX source).
* [B00] J. Bourgain, *Positive Lyapounov exponents for most energies*, in: Geometric Aspects of Functional Analysis, Lecture Notes in Math. 1745 (2000), 37-66. Not read.
* [BG] J. Bourgain, M. Goldstein, *On nonperturbative localization with quasi-periodic potential*, Ann. of Math. (2) 152 (2000), no. 3, 835-879, arXiv:math-ph/0011053v1. The definition of localization on p. 836.
* [C] R. Carmona, *One-dimensional Schroedinger operators with random or deterministic potentials: New spectral types*, J. Funct. Anal. 51 (1983), no. 2, 229-258. Lemma II.2.
* [D] D. Damanik, *Lyapunov exponents and spectral analysis of ergodic Schroedinger operators: a survey of Kotani theory and its applications*, Proc. Sympos. Pure Math. 76.2 (2007), 539-563, arXiv:math-ph/0605054. Theorem 9, p. 17 of the arXiv version.
* [DK] D. Damanik, R. Killip, *Almost everywhere positivity of the Lyapunov exponent for the doubling map*, Comm. Math. Phys. 257 (2005), no. 2, 287-290, arXiv:math-ph/0405061v2. Corollary 1, p. 2 of the arXiv version.
* [DMS] R. del Rio, N. Makarov, B. Simon, *Operators with singular continuous spectrum: II. Rank one operators*, Comm. Math. Phys. 165 (1994), 59-67. Corollary 4.2, p. 65.
* [DSS] R. del Rio, B. Simon, G. Stolz, *Stability of spectral types for Sturm-Liouville operators*, Math. Res. Lett. 1 (1994), no. 4, 437-450. Corollary 3.2, p. 443; Jacobi matrices: p. 439.
* [FL] R. L. Frank, S. Larson, *Discrete Schroedinger operators with decaying and oscillating potentials*, St. Petersburg Math. J. 35 (2024), no. 1, 233-244, arXiv:2108.05083v2. Proposition 1.2 (3), p. 3, and Appendix A, p. 11-13 of the arXiv version.
* [G] A. Ya. Gordon, *Pure point spectrum under 1-parameter perturbations and instability of Anderson localization*, Comm. Math. Phys. 164 (1994), 489-505. Theorem 1, p. 490.
* [G90] A. Ya. Gordon, *Deterministic potential with a pure point spectrum*, Math. Notes 48 (1990), no. 6, 1197-1203. Seen only in a review and through [LS98].
* [GHLM] A. Gordon, J. Holt, A. Laptev, S. Molchanov, *On the Simon-Spencer theorem*, J. Math. Phys. Anal. Geom. 4 (2008), no. 1, 108-120. Theorem 1.5, p. 111; p. 119.
* [GMT] A. Ya. Gordon, S. A. Molchanov, B. Tsagani, *Spectral theory of one-dimensional Schroedinger operators with strongly fluctuating potentials*, Funct. Anal. Appl. 25 (1991), no. 3, 236-238. Quoted from [R97].
* [K86] S. Kotani, *Lyapunov exponents and spectra for one-dimensional random Schroedinger operators*, in: Random Matrices and Their Applications, Contemp. Math. 50 (1986), 277-286. Seen only in a review.
* [K89] S. Kotani, *Jacobi matrices with random potentials taking finitely many values*, Rev. Math. Phys. 1 (1989), no. 1, 129-133. Quoted from [D].
* [KLS] A. Kiselev, Y. Last, B. Simon, *Modified Pruefer and EFGP transforms and the spectral analysis of one-dimensional Schroedinger operators*, Comm. Math. Phys. 194 (1998), no. 1, 1-45. Theorem 1.7, p. 6.
* [KMP90] W. Kirsch, S. A. Molchanov, L. A. Pastur, *One-dimensional Schroedinger operator with unbounded potential: The pure point spectrum*, Funct. Anal. Appl. 24 (1990), no. 3, 176-186. Seen only in a review.
* [KMP92] W. Kirsch, S. A. Molchanov, L. A. Pastur, *One dimensional Schroedinger operators with high potential barriers*, Oper. Theory Adv. Appl. 57 (1992), 163-170. Seen only in a review and through [LS98].
* [KMPV] W. Kirsch, S. A. Molchanov, L. A. Pastur, B. Vainberg, *Quasi 1D localization: deterministic and random potentials*, Markov Process. Related Fields 9 (2003), no. 4, 687-708. Only the abstract was read.
* [Kr] H. Krueger, *Probabilistic averages of Jacobi operators*, Comm. Math. Phys. 295 (2010), no. 3, 853-875, arXiv:0904.4226v1. Theorem 4.1, p. 6-7 of the arXiv version.
* [Kr11] H. Krueger, *Schroedinger operators with potential V(n) = n^(-gamma) cos(2 pi n^rho)*, in: Entropy and the Quantum II, Contemp. Math. 552 (2011), 109-116. Theorem 1.2 and Remark 1.4, p. 110.
* [LS98] Y. Last, B. Simon, *Modified Pruefer and EFGP transforms and deterministic models with dense point spectrum*, J. Funct. Anal. 154 (1998), no. 2, 513-530. Theorem 1.1, p. 514; Theorem 2.1, p. 518.
* [LS99] Y. Last, B. Simon, *Eigenfunctions, transfer matrices, and absolutely continuous spectrum of one-dimensional Schroedinger operators*, Invent. Math. 135 (1999), no. 2, 329-367, arXiv:math-ph/9907023. (3.12), (3.13), p. 345; Theorems 8.1 to 8.3, p. 360-362.
* [MZ] S. Molchanov, L. Zheng, *Cluster expansion of the resolvent for the Schroedinger operator on non-percolating graphs with applications to Simon-Spencer type theorems and localization*, J. Spectr. Theory 7 (2017), no. 3, 733-770. Theorem III, p. 761.
* [R] C. Remling, *The absolutely continuous spectrum of Jacobi matrices*, Ann. of Math. (2) 174 (2011), 125-171, arXiv:0706.1101v2. Theorem 1.1, p. 127.
* [R97] C. Remling, *Some Schroedinger operators with power-decaying potentials and pure point spectrum*, Comm. Math. Phys. 186 (1997), no. 2, 481-493. Read in the version mp_arc 97-19: introduction and Section 2.
* [R98] C. Remling, *Some Schroedinger operators with power-decaying potentials and pure point spectrum, II. The discrete case*, Helv. Phys. Acta 71 (1998), 200-213. Theorem 2.1, p. 201.
* [S] B. Simon, *Spectral analysis of rank one perturbations and applications*, CRM Proc. Lecture Notes 8 (1995), 109-149. Theorem 1.8, p. 117.
* [S07] B. Simon, *Orthogonal polynomials with exponentially decaying recursion coefficients*, in: Probability and Mathematical Physics, CRM Proc. Lecture Notes 42 (2007), 453-463, arXiv:math/0603099v1. Theorem 2.1 and (2.7), p. 5 of the arXiv version.
* [St] G. Stolz, *Localization for Schroedinger operators with effective barriers*, J. Funct. Anal. 146 (1997), no. 2, 416-429. Theorems 1 and 2, p. 417-418.
* [SW] B. Simon, T. Wolff, *Singular continuous spectrum under rank one perturbations and localization for random Hamiltonians*, Comm. Pure Appl. Math. 39 (1986), no. 1, 75-90. Theorem 2, p. 76.
* [SZ] B. Simon, Y. Zhu, *The Lyapunov exponents for Schroedinger operators with slowly oscillating potentials*, J. Funct. Anal. 140 (1996), no. 2, 541-556. Theorem 4.1, p. 555.
* [Z] A. Zlatos, *Sparse potentials with fractional Hausdorff dimension*, J. Funct. Anal. 207 (2004), no. 1, 216-252, arXiv:math-ph/0210054v1. Theorems 4.1 and 6.3, p. 14 and 23 of the arXiv version.
