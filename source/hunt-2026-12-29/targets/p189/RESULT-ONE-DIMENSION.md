*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). The audit `AUDIT-ONE-DIMENSION.md` is about the first version. It finds no error in any proof. This is the second version; it contains the corrections of the audit (one clarifying sentence, a longer list in Section 4.2, credits). Two pieces are new: the remark after Lemma 2, and Section 3.4. The auditor proposed both and checked the exponents; the proof of Section 3.4 was written afterwards by the author, and it was read once more by another AI agent, but it did not go through a separate audit. Theorems 1 to 3 do not use it. The sha256 of the file before this heading is 3e03198a703eae23b254eb640cd261cdac542ff08ba1bf66bd042945511f7f0f. The proof is unrefereed and has not been checked by a human.*

# Small denominators for the one-dimensional Anderson model close to the counting bound, and the random discrete nonlinear Schrödinger equation in dimension one

This note improves the exponents of two companion notes in dimension one: [G] (*The maximum does not decay like a power of time …*) and [M] (*Moments grow at most with a very small speed, for all times*). The new part is the estimate of small denominators, Proposition 1. Its proof is given completely in Sections 1–3, up to three standard facts (the estimates of Wegner and Minami, and localization in finite intervals), which are proved in [G]. The consequences follow from the proofs in [G] and [M] with other parameters; Section 4 goes through the places where the parameters enter.

## 0. Results

**Setting.** Let \(\varepsilon\neq0\), and let \(V=(V_x)_{x\in\mathbb Z}\) be independent random variables with one common density \(\rho\), which is bounded and has compact support. \(H_\Lambda\) is the restriction of \(\varepsilon\Delta+V\) to \(\ell^2(\Lambda)\), \(\Lambda\) an interval; \((\Delta\psi)(x)=\psi(x+1)+\psi(x-1)\). There is no condition on the size of \(\varepsilon\).

For \(\Lambda=\{b-R,\dots,b+R\}\) let \(E_1<\dots<E_{2R+1}\) be the eigenvalues of \(H_\Lambda\) in increasing order (they are simple, because \(H_\Lambda\) is a Jacobi matrix with off-diagonal entries \(\varepsilon\ne0\)), and let \(\varphi_i\) be real orthonormal eigenvectors, \(H_\Lambda\varphi_i=E_i\varphi_i\); they are unique up to the sign. The *centre* \(x_i\) of \(\varphi_i\) is the smallest point at which \(|\varphi_i|\) is maximal. For \(k\in\mathbb Z^{2R+1}\) let \(|k|_1=\sum_i|k_i|\) and \(\operatorname{supp}k=\{i:k_i\ne0\}\).

**Proposition 1 (small denominators).** Let \(A\ge1\). There is \(C_*=C_*(A,\varepsilon,\rho)\) such that for all integers \(m\ge2\), \(R\ge2\) with \(R\ge C_*\,m\log m\,\log R\), all \(\kappa\in(0,R^{-C_*m\log m}]\) and all \(b\in\mathbb Z\), with probability at least \(1-R^{-A}\)

\[ \Bigl|\sum_ik_iE_i\Bigr|\ge\kappa\qquad\text{for all }k\in\mathbb Z^{2R+1}\text{ with }0<|k|_1\le m\text{ and }|x_i-b|\le\tfrac R2\text{ for all }i\in\operatorname{supp}k . \tag{0.1}\]

*How good is this?* By the pigeonhole principle the smallest of the numbers in (0.1) is at most \(\exp(-c\,m\log(R/m))\), if at least \(R/4\) of the centres satisfy \(|x_i-b|\le\frac R2\) and \(R\ge Cm\); by localization this is the case with a probability close to 1 (Section 5.1). So for \(m\le R^{1/2}\) the condition on \(\log\frac1\kappa\) is optimal up to the factor \(\log m\) and a constant. In [G, Proposition 2] (every dimension in which the localization hypothesis (LOC) of [G] holds) it is \(\log\frac1\kappa\ge C_*m^2\log R\), and in [V1, Proposition 3] it is \(\log\frac1\kappa\ge C(m^3+m\log R)\); up to constants the last condition is the weakest of the three if \(m^2\le\log m\,\log R\), and Proposition 1 is better for larger \(m\). In Section 3.4 the condition \(\log\frac1\kappa\ge C(m^2+m\log R)\) is shown to be sufficient as well; it is optimal up to a constant if \(m\le\log R\).

**The nonlinear equation.** Let \(p\ge1\) be an integer, \(\lambda\in\mathbb R\), and let \(u\) be the solution of

\[ i\,\partial_tu=\varepsilon\Delta u+Vu+\lambda|u|^{2p}u\quad\text{on }\mathbb Z,\qquad u(0)\in\ell^2(\mathbb Z),\ u(0)\ne0 . \tag{0.2}\]

\(\nu=\sum_x|u(x,t)|^2\) is conserved. Let \(M(t)=\max_x|u(x,t)|^2\), and for \(q\ge1\) let \(X_q(t)=\bigl(\frac1\nu\sum_x|x|^q|u(x,t)|^2\bigr)^{1/q}\).

**Theorem 1 (the maximum).** There is an event \(\Omega_0\) of probability one, which depends only on \(\varepsilon,\rho\), and for every \(p\ge1\) there is \(C=C(p,\varepsilon,\rho)\), such that for all \(V\in\Omega_0\), \(p\ge1\), \(\lambda\in\mathbb R\) and all \(u(0)\in\ell^2(\mathbb Z)\), \(u(0)\neq0\), there is \(t^*<\infty\) with

\[ M(t)\ \ge\ \exp\bigl(-C\,(\log t)^{1/2}\log\log t\bigr)\qquad\text{for all }t\ge t^* . \]

For fixed \(p,\lambda,u(0)\) the time \(t^*\) can be chosen as a random variable with finite moments of all orders. Consequently the participation number \(P(t)=\bigl(\sum_x|u|^2\bigr)^2/\sum_x|u|^4\) is at most \(\nu^2\exp\bigl(2C(\log t)^{1/2}\log\log t\bigr)\) for \(t\ge t^*\).

**Theorem 2 (norm outside a ball, long finite times).** Let \(p\ge1\). There are \(c>0\) and \(s_0\in(0,\frac1{16})\), which depend only on \(p,\varepsilon,\rho\), such that Theorem B of [G] holds for \(D=1\) with

\[ \mathcal T(s)=\exp\Bigl(c\,\frac{(\log\frac1s)^2}{(\log\log\frac1s)^2}\Bigr),\qquad W(s)=\bigl(\log\tfrac1s\bigr)^5 : \]

for all \(\nu_0>0\), all \(\lambda\) with \(0<s:=|\lambda|^{1/p}\nu_0\le s_0\) and all \(X\in[0,s^{-c}]\), with probability at least \(1-1/\mathcal T(s)\) every solution of (0.2) with \(\sum_x|u(x,0)|^2\le\nu_0\) satisfies \(\sum_{|x|>X+W(s)}|u(x,t)|^2\le\sum_{|x|>X}|u(x,0)|^2+s^{p-1/2}\nu_0\) for \(|t|\le\mathcal T(s)\).

**Theorem 3 (moments, all times).** For \(D=1\) and every \(\varepsilon\ne0\), Theorem 1, Corollaries 1 and 2 and Theorem 2 of [M] hold with

\[ \Theta(s)=\frac{(\log\frac1s)^2}{(\log\log\frac1s)^2},\qquad v_c(s)=e^{-c\,\Theta(s)} . \]

Explicitly, [M, Theorem 1] is the following statement. There are \(c>0\), \(s_0\in(0,\frac1{16})\), \(C_0<\infty\), which depend only on \(p,\varepsilon,\rho\), and for almost every \(V\) a number \(C_V<\infty\), such that for all \(q\ge1\), \(\lambda\in\mathbb R\), \(d_0\ge0\), all solutions with \(X_q(0)<\infty\), all \(t\ge0\) and all \(s\in(0,s_0]\) with \(|\lambda|^{1/p}|u(x,t')|^2\le s\) for \(t'\in[0,t]\), \(|x|\ge d_0\):

\[ X_q(t)\ \le\ 10\,\bigl(X_q(0)+d_0\bigr)+C_V+q\,\bigl(\log\tfrac1s\bigr)^{C_0}+q\,v_c(s)\,t . \]

In particular (\(d_0=0\), \(q=2\)), for almost every \(V\), all \(\lambda\ne0\), all \(u(0)\) with finite second moment and \(s:=|\lambda|^{1/p}\nu\le s_0\), and all \(t\in\mathbb R\)

\[ X_2(t)\ \le\ 10\,X_2(0)+C_V+2\bigl(\log\tfrac1s\bigr)^{C_0}+2\exp\Bigl(-c\,\frac{(\log\frac1s)^2}{(\log\log\frac1s)^2}\Bigr)|t| . \]

| dimension one, every hopping | version 1 [V1] | [G], [M] | this note | limit of the scheme (Section 5.1; the last two rows are informal) |
|---|---|---|---|---|
| \(\log\frac1\kappa\) in (0.1), up to constants | \(m^3+m\log R\) | \(m^2\log R\) | \(m\log m\log R\) | \(m\log R\) (for \(m\le R^{1/2}\)) |
| \(-\log M(t)\le C\cdot\) | \((\log t)^{3/4}\) | \((\log t)^{2/3}(\log\log t)^{1/3}\) | \((\log t)^{1/2}\log\log t\) | \((\log t)^{1/2}(\log\log t)^{1/2}\) |
| \(\Theta(s)\), \(L=\log\frac1s\) | \(L^{4/3}\) | \(L^{3/2}(\log L)^{-1/2}\) | \(L^2(\log L)^{-2}\) | \(L^2(\log L)^{-1}\) |

**The idea of Proposition 1.** Suppose that \(f_k=\sum_ik_iE_i\) is very small. The derivative of \(f_k\) with respect to \(V_x\) is \(\sum_ik_i\varphi_i(x)^2\). If one of these derivatives is not small, then \(f_k\) is small only with a small probability, and this probability can be summed over all \(k\). So suppose that all of them are small, in particular on an interval \(I\) of about \(m\log m\) points to the right of all centres. There \(\varphi_i(x)=b_i\psi_i(x)\), where \(\psi_i\) is the solution of the eigenvalue equation that is built from the right end of \(I\). Up to very small errors the energy and the initial values of \(\psi_i\) do not depend on the potential in \(I\); this potential enters only through the recursion. The numbers \(c_i=k_ib_i^2\) are unknown, but they are *constants*: \(\sum_ic_i\psi_i(x)^2\approx0\) for all \(x\in I\). For a random potential this is very unlikely, for all vectors \(c\) at the same time. To see this we go through \(I\) from right to left in about \(\log_2m\) steps. In each step \(2q\) new sites are used, \(q=|\operatorname{supp}k|\), and the dimension of the space of the possible vectors \(c\) is divided by 2, with probability at least \(1-R^{-Cq}\) and with a loss of a factor \(R^{Cq}\) in the precision (Lemma 2). The reason is that a determinant of \(d\) rows, which is a polynomial in the new variables, is the product of \(d\) singular values. So one estimate for the determinant with the exponent \(1/(4d)\) is enough to control half of the singular values.

## 1. Conventions and three elementary facts

**1.1 Conventions.** If \(\varepsilon<0\), the unitary map \(\psi(x)\mapsto(-1)^x\psi(x)\) changes the sign of \(\varepsilon\), and it changes neither the eigenvalues nor the numbers \(|\varphi_i(x)|\). If \(\varepsilon>0\), we divide \(H_\Lambda\) by \(\varepsilon\); then \(\kappa\) becomes \(\kappa/\varepsilon\), and this can be absorbed in \(C_*\), because \(R\ge C_*m\log m\log R\) is large if \(C_*\) is large. So in the proof of Proposition 1 we may assume

\[ \varepsilon=1,\qquad b=0,\qquad\rho\le\rho_0,\qquad\operatorname{supp}\rho\subset[-B,B],\quad B\ge1,\qquad|V_x|\le B\ \text{for all }x . \]

Put \(N=2R+1\), \(\Lambda=\{-R,\dots,R\}\), \(H=H_\Lambda\), \(B_2=B+2\), \(D_0=2B+4\). All eigenvalues of \(H_{\Lambda'}\), \(\Lambda'\) an interval, lie in \([-B_2,B_2]\). A solution of \(\psi(x+1)+\psi(x-1)+V_x\psi(x)=e\psi(x)\) with \(|e|\le B_2\) satisfies

\[ \binom{\psi(x-1)}{\psi(x)}=\begin{pmatrix}e-V_x&-1\\1&0\end{pmatrix}\binom{\psi(x)}{\psi(x+1)}, \tag{1.1}\]

and this matrix and its inverse have norm at most \(|e-V_x|+1\le D_0\). \(C\) denotes constants that depend only on \(A,B,\rho\); they may change from line to line. \(C_*\) is chosen at the end, large with respect to all of them. In particular we may assume that \(N\) is larger than any given constant, and \(m\le N\).

**1.2 Polynomials in one variable.** *Let \(P\) be a real polynomial of degree at most \(\mathfrak n\ge1\), and let \(I\) be an interval of finite length \(|I|\).*

(a) *If \(E\subset I\) is measurable and \(|E|>0\), then \(\sup_I|P|\le\bigl(6|I|/|E|\bigr)^{\mathfrak n}\sup_E|P|\).*

(b) *If \(a\) is the coefficient of \(v^{\mathfrak n}\) in \(P(v)\), then \(\sup_{|v|\le B_2}|P(v)|\ge|a|\).*

(c) *Let \(v\) be a random variable with a density that is at most \(\rho_0\) and vanishes outside \([-B,B]\). With \(C_1=1+12B_2\rho_0\) and \(S=\sup_{|v|\le B_2}|P(v)|>0\) we have \(\mathbb E\,|P(v)|^{-1/(2\mathfrak n)}\le C_1\,S^{-1/(2\mathfrak n)}\).*

*Proof.* (a) (Remez.) In the closure of \(E\) there are points \(t_0<\dots<t_{\mathfrak n}\) with \(t_{j+1}-t_j\ge|E|/\mathfrak n\). By Lagrange's formula, for \(x\in I\), \(|P(x)|\le\sup_E|P|\sum_j\prod_{i\ne j}\frac{|x-t_i|}{|t_j-t_i|}\le\sup_E|P|\,\bigl(\frac{|I|\mathfrak n}{|E|}\bigr)^{\mathfrak n}\sum_j\frac1{j!(\mathfrak n-j)!}\). The last sum is \(2^{\mathfrak n}/\mathfrak n!\), and \(\mathfrak n^{\mathfrak n}/\mathfrak n!\le e^{\mathfrak n}\), \(2e<6\).

(b) By Chebyshev's theorem \(\sup_{|v|\le B_2}|P|\ge2(B_2/2)^{\mathfrak n}|a|\), and \(B_2\ge2\).

(c) By (a) with \(I=[-B_2,B_2]\), the set of \(v\in I\) with \(|P(v)|\le\delta S\) has measure at most \(12B_2\,\delta^{1/\mathfrak n}\), so \(\mathbb P(|P(v)|\le\delta S)\le12B_2\rho_0\,\delta^{1/\mathfrak n}\). Hence \(\mathbb E\bigl(|P(v)|/S\bigr)^{-1/(2\mathfrak n)}\le1+\int_1^\infty\mathbb P\bigl(|P(v)|\le y^{-2\mathfrak n}S\bigr)dy\le1+12B_2\rho_0\int_1^\infty y^{-2}dy\). \(\square\)

**1.3 Polynomials in several variables.** *Let \(P(v_1,\dots,v_l)\) be a real polynomial that has degree at most \(\mathfrak n\ge1\) in each variable, let \(v_1,\dots,v_l\) be independent random variables as in 1.2(c), and let \(0<\Sigma\le S:=\sup_{|v_1|,\dots,|v_l|\le B_2}|P|\). Then \(\mathbb P\bigl(|P(v)|\le\delta\,\Sigma\bigr)\le C_1^{\,l}\,\delta^{1/(2\mathfrak n)}\) for all \(\delta>0\).*

*Proof.* Let \(\tau=\frac1{2\mathfrak n}\), and for \(0\le j\le l\) let \(F_j(v_{j+1},\dots,v_l)=\sup_{|v_1|,\dots,|v_j|\le B_2}|P|\). So \(F_0=|P|\) and \(F_l=S\). We claim that \(\mathbb E_{v_{j+1}}F_j^{-\tau}\le C_1F_{j+1}^{-\tau}\) if \(F_{j+1}>0\). Fix \(v_{j+2},\dots,v_l\), and let \((v_1^*,\dots,v_{j+1}^*)\) be a point at which the supremum in the definition of \(F_{j+1}\) is attained. The polynomial \(\mathsf p(v)=P(v_1^*,\dots,v_j^*,v,v_{j+2},\dots,v_l)\) satisfies \(|\mathsf p(v)|\le F_j(v,v_{j+2},\dots)\) for all \(v\), and \(\sup_{|v|\le B_2}|\mathsf p|\ge|\mathsf p(v_{j+1}^*)|=F_{j+1}\). So the claim follows from 1.2(c). The functions \(F_j\) are positive for almost all values of their variables, because \(P\neq0\). By induction \(\mathbb E|P(v)|^{-\tau}\le C_1^{\,l}S^{-\tau}\le C_1^{\,l}\Sigma^{-\tau}\), and Chebyshev's inequality gives the assertion. \(\square\)

**1.4 An ordering of the energies.** *Let \(0<\gamma\le1\), and let \(e_1,\dots,e_q\) be real numbers with mutual distances at least \(\gamma\). They can be numbered in such a way that the \(q\times q\) matrix \(\mathsf Q=\bigl(Q_s(e_i)\bigr)_{0\le s\le q-1,\ 1\le i\le q}\), \(Q_s(e)=\prod_{l=1}^s(e-e_l)^2\), satisfies*

\[ |\mathsf Qa|\ \ge\ 2^{-q}\gamma^{2q}\,|a|\qquad\text{for all }a\in\mathbb R^q \tag{1.2}\]

*(Euclidean norms).*

*Proof.* Let \(e_1\) be arbitrary, and if \(e_1,\dots,e_s\) are chosen, let \(e_{s+1}\) be one of the remaining numbers for which \(Q_s\) is maximal (Leja's ordering). Then \(Q_s(e_i)=0\) for \(i\le s\), \(0\le Q_s(e_i)\le Q_s(e_{s+1})\) for \(i>s\), and \(Q_s(e_{s+1})\ge\gamma^{2s}\ge\gamma^{2q}\). Let \(w=\mathsf Qa\). From \(w_s=\sum_{i>s}Q_s(e_i)a_i\) we get \(|a_{s+1}|\le\gamma^{-2q}|w_s|+\sum_{i>s+1}|a_i|\). So \(S_s=\sum_{i>s}|a_i|\) satisfies \(S_s\le2S_{s+1}+\gamma^{-2q}|w|_\infty\) and \(S_q=0\). Hence \(|a|\le S_0\le2^q\gamma^{-2q}|w|_\infty\le2^q\gamma^{-2q}|w|\). \(\square\)

## 2. The main lemma: solutions with different energies are quantitatively independent

Let \(N\ge q\ge1\) be integers (in Section 3, \(N=2R+1\)), let \(a\ge1\), and \(\gamma=N^{-a}\). Let \(e_1,\dots,e_q\in[-B_2,B_2]\) have mutual distances at least \(\gamma\), and let \(M_1,\dots,M_q\) be real numbers with \(|M_i|\le1/\gamma\). For real numbers \(v_1,v_2,\dots\) let

\[ \psi_i(0)=M_i,\qquad\psi_i(1)=1,\qquad\psi_i(j+1)=(e_i-v_j)\,\psi_i(j)-\psi_i(j-1)\quad(j\ge1). \tag{2.1}\]

So \(\psi_i(j)\) is a polynomial in \(v_1,\dots,v_{j-1}\), of degree at most 1 in each of these variables. Put

\[ \sigma_*=\lfloor\log_2q\rfloor+1,\qquad J_q=2q\,\sigma_* . \]

**Lemma 2.** *Let \(v_1,v_2,\dots\) be independent random variables, each with a density that is at most \(\rho_0\) and vanishes outside \([-B,B]\). For every \(A_1\ge1\) there is \(C_2=C_2(A_1,a,B,\rho_0)\) such that for \(N\ge C_2\), with \(\eta_q=N^{-C_2q\sigma_*}\),*

\[ \mathbb P\Bigl(\text{there is }c\in\mathbb R^q\text{ with }|c|=1\text{ and }\Bigl|\sum_{i=1}^qc_i\,\psi_i(j)^2\Bigr|\le\eta_q\ \text{ for all }1\le j\le J_q\Bigr)\le N^{-A_1q}. \]

The energies \(e_i\) and the numbers \(M_i\) are fixed here. It is important that the vector \(c\) is arbitrary.

*Remark (there is no deterministic version).* Let \(q=2\), and let \(e_1\ne e_2\), \(M_1,M_2\) be given. For the potential \(v_1=\frac12(e_1+e_2-M_1-M_2)\), \(v_j=\frac12(e_1+e_2)\) for \(j\ge2\), we have \(\psi_2(j)=(-1)^{j-1}\psi_1(j)\) for all \(j\ge1\): this is true for \(j=1\), and for \(j=2\) because \(e_1-v_1-M_1=-(e_2-v_1-M_2)\); the step from \(j-1,j\) to \(j+1\) follows from (2.1) and \(e_1-v_j=-(e_2-v_j)\). So \(\psi_1(j)^2-\psi_2(j)^2=0\) for all \(j\ge1\). If these values \(v_j\) lie in the interior of a set on which \(\rho\) is positive, then the probability in Lemma 2 is positive for every \(\eta_q>0\).

*Proof.* \(C\) denotes constants that depend only on \(A_1,a,B,\rho_0\). For \(j\ge0\) let \(r(j)=(\psi_1(j)^2,\dots,\psi_q(j)^2)\in\mathbb R^q\). The matrices in (2.1) and their inverses have norm at most \(D_0\), and \(1\le|(\psi_i(0),\psi_i(1))|\le2/\gamma\). As \(J_q\le4q\log_2(2q)\le Cq\log N\), we get for \(0\le j\le J_q\)

\[ N^{-Cq}\le D_0^{-J_q}\le\bigl|\bigl(\psi_i(j),\psi_i(j+1)\bigr)\bigr|\le\tfrac2\gamma D_0^{J_q}\le N^{Cq},\qquad|r(j)|\le N^{Cq}. \tag{2.2}\]

(\(D_0^{J_q}\le e^{Cq\log(2q)}\le N^{Cq}\), since \(q\le N\).)

**One stage.** Let \(1\le\sigma\le\sigma_*\) and \(y=2q(\sigma-1)\). Stage \(\sigma\) uses the variables \(v_{y+1},\dots,v_{y+2q-1}\) and the rows \(r(y+2),r(y+4),\dots,r(y+2q)\). Let \(\mathcal F\) be the \(\sigma\)-algebra generated by \(v_1,\dots,v_y\) ("the past"). The numbers \(\psi_i(y),\psi_i(y+1)\) are \(\mathcal F\)-measurable. Let \(K\subset\mathbb R^q\) be a subspace of dimension \(d\ge1\) which is \(\mathcal F\)-measurable, with an orthonormal basis \(\beta^{(1)},\dots,\beta^{(d)}\). The basis can be chosen \(\mathcal F\)-measurable: apply the Gram–Schmidt procedure to the orthogonal projections of the standard basis vectors to \(K\).

*Claim 1. There are \(\mathcal F\)-measurable numbers \(0\le s_1<\dots<s_d\le q-1\) such that the determinant*

\[ \mathfrak D=\det\Bigl(\bigl\langle r(y+2s_l+2),\beta^{(h)}\bigr\rangle\Bigr)_{1\le l,h\le d}, \]

*as a polynomial in \(v_{y+1},\dots,v_{y+2q-1}\), satisfies \(\sup|\mathfrak D|\ge\Sigma:=N^{-C_3qd}\), where the supremum is over \(|v_{y+1}|,\dots,|v_{y+2q-1}|\le B_2\).*

Proof of Claim 1. We condition on \(\mathcal F\), and write \(g_i(j)=\psi_i(y+j)\), \(w_0=v_{y+1}\), \(T_s=v_{y+2s}\) and \(w_s=v_{y+2s+1}\) for \(1\le s\le q-1\).

(i) *Choice of \(w_0\).* Let \(\varrho_i=|(g_i(0),g_i(1))|\) and \(h=1/(8B_2q)\). There is \(w_0\in[-2,2]\) with \(|g_i(2)|=|(e_i-w_0)g_i(1)-g_i(0)|\ge h\varrho_i\) for all \(i\). Indeed, if \(|g_i(1)|\le\varrho_i/(8B_2)\), then \(|g_i(0)|\ge\frac9{10}\varrho_i\) and \(|(e_i-w_0)g_i(1)|\le2B_2\cdot\frac{\varrho_i}{8B_2}=\frac14\varrho_i\) for all \(w_0\in[-2,2]\), so the inequality holds. If \(|g_i(1)|>\varrho_i/(8B_2)\), then the set of the \(w_0\) for which it is violated is an interval of length at most \(2h\varrho_i/|g_i(1)|\le16B_2h=2/q\). The total length of these at most \(q\) intervals is at most \(2<4\).

(ii) *The leading coefficient.* By (2.1), \(g_i(2s+1)=(e_i-T_s)g_i(2s)-g_i(2s-1)\) and \(g_i(2s+2)=(e_i-w_s)g_i(2s+1)-g_i(2s)\) for \(1\le s\le q-1\). By induction, \(g_i(2s+2)\) has degree at most 1 in each of \(T_1,\dots,T_s\), it does not depend on \(T_{s+1},\dots,T_{q-1}\), and the coefficient of the product \(T_1T_2\cdots T_s\) is \((-1)^s\prod_{l=1}^s(e_i-w_l)\cdot g_i(2)\). So \(r(y+2s+2)_i=g_i(2s+2)^2\) has degree at most 2 in each of \(T_1,\dots,T_s\), and the coefficient of \(T_1^2\cdots T_s^2\) is \(\prod_{l=1}^s(e_i-w_l)^2\,g_i(2)^2\). Consequently, for any \(s_1<\dots<s_d\), the degree of \(\mathfrak D\) in \(T_s\) is at most \(2\,\#\{l:s_l\ge s\}\), and the coefficient of the monomial with exactly these exponents is the determinant \(\mathfrak D_0\) below. (In the expansion of the determinant \(\mathfrak D\) the factor from row \(l\) contains \(T_s\) at most with the exponent 2 if \(s\le s_l\), and not at all if \(s>s_l\). So all exponents are maximal only if every row \(l\) contributes its monomial \(T_1^2\cdots T_{s_l}^2\).)

\[ \mathfrak D_0=\det\Bigl(\sum_{i=1}^q\prod_{t=1}^{s_l}(e_i-w_t)^2\,g_i(2)^2\,\beta_i^{(h)}\Bigr)_{l,h} . \]

By 1.2(b), applied to one variable \(T_s\) after the other, \(\sup_{|T_1|,\dots,|T_{q-1}|\le B_2}|\mathfrak D|\ge|\mathfrak D_0|\) for all values of \(w_0,\dots,w_{q-1}\). (If the exponent of \(T_s\) is 0, then \(\mathfrak D\) does not depend on \(T_s\), and there is nothing to do.)

(iii) *Choice of \(w_1,\dots,w_{q-1}\) and of the rows.* Number \(e_1,\dots,e_q\) as in 1.4 (the coordinates of \(\mathbb R^q\) are permuted accordingly), and let \(w_s=e_s\in[-B_2,B_2]\). Then \(\mathfrak D_0\) is the minor with the rows \(s_1,\dots,s_d\) of the \(q\times d\) matrix \(\mathsf M=\mathsf Q\operatorname{diag}(g_i(2)^2)(\beta^{(1)},\dots,\beta^{(d)})\). By (1.2), (i) and (2.2), for \(z\in\mathbb R^d\)

\[ |\mathsf Mz|\ge2^{-q}\gamma^{2q}\min_i g_i(2)^2\,|z|\ge2^{-q}\gamma^{2q}h^2D_0^{-2J_q}|z|\ge N^{-Cq}|z| . \]

So \(\det(\mathsf M^T\mathsf M)\ge N^{-2Cqd}\). By the Cauchy–Binet formula \(\det(\mathsf M^T\mathsf M)\) is the sum of the squares of all \(\binom qd\le2^q\) minors with \(d\) rows. So there are \(s_1<\dots<s_d\) with \(|\mathfrak D_0|\ge2^{-q/2}N^{-Cqd}\ge N^{-C_3qd}\). With (ii) we get \(\sup|\mathfrak D|\ge\Sigma\) for at least one \(d\)-tuple \((s_1,\dots,s_d)\). For each \(d\)-tuple the number \(\sup|\mathfrak D|\) is a continuous function of the numbers \(\psi_i(y),\psi_i(y+1)\) and \(\beta_i^{(h)}\), hence \(\mathcal F\)-measurable. We take the \(d\)-tuple for which it is largest, and the first one in lexicographic order if there are several. (The numbers \(w_0,\dots,w_{q-1}\) are used only for the lower bound.) This proves Claim 1.

*Claim 2. There is \(C_4\) such that, with conditional probability at least \(1-N^{-(A_1+1)q}\) given \(\mathcal F\), there is a subspace \(K'\subset K\) with \(\dim K'\le d/2\), which is determined by \(v_1,\dots,v_{y+2q-1}\), such that for every \(\zeta\ge0\) and all \(c\in\mathbb R^q\)*

\[ |c|\le1,\quad\operatorname{dist}(c,K)\le\zeta,\quad|\langle r(j),c\rangle|\le\zeta\ \text{for }y<j\le y+2q\qquad\Longrightarrow\qquad\operatorname{dist}(c,K')\le N^{C_4q}\zeta . \]

Proof of Claim 2. Choose the rows as in Claim 1. \(\mathfrak D\) has degree at most \(2d\) in each of the \(2q-1\) variables. So by 1.3 with \(\mathfrak n=2d\), \(l=2q-1\) and \(\delta=N^{-C_5qd}\),

\[ \mathbb P\bigl(|\mathfrak D|\le\delta\Sigma\bigm|\mathcal F\bigr)\le C_1^{2q}\,\delta^{1/(4d)}=C_1^{2q}N^{-C_5q/4}\le N^{-(A_1+1)q}, \]

if \(C_5=4(A_1+2)\) and \(N\ge C_1^2\). Suppose now that \(|\mathfrak D|>\delta\Sigma=N^{-(C_3+C_5)qd}\). Let \(\mathsf N\) be the \(d\times d\) matrix with determinant \(\mathfrak D\), regarded as a linear map from \(K\) to \(\mathbb R^d\), \(\mathsf Nc=\bigl(\langle r(y+2s_l+2),c\rangle\bigr)_l\). By (2.2) its norm is at most \(N^{C_6q}\) with some \(C_6\ge0\). Let \(\omega=N^{-(2C_3+2C_5+2C_6+1)q}\), and let \(K'\) be the span of the right singular vectors of \(\mathsf N\) that belong to singular values \(<\omega\); this is the range of the spectral projection of \(\mathsf N^T\mathsf N\) for the interval \([0,\omega^2)\), so it depends measurably on \(v_1,\dots,v_{y+2q-1}\). On the exceptional event \(|\mathfrak D|\le\delta\Sigma\), which is determined by the same variables, we put \(K'=\{0\}\). If \(\dim K'>d/2\), then \(|\mathfrak D|\), the product of the singular values, would be at most \(\omega^{d/2}N^{C_6qd}<N^{-(C_3+C_5)qd}\), a contradiction. So \(\dim K'\le d/2\).

Let \(c\) be as in the claim, let \(c'\) be its orthogonal projection to \(K\), and \(c'=c''+c'''\) with \(c''\in K'\), \(c'''\perp K'\), \(c'''\in K\). Then \(|\mathsf Nc'|\ge\omega|c'''|\), because \(\mathsf Nc''\perp\mathsf Nc'''\). On the other hand every component of \(\mathsf Nc'\) is at most \(\zeta+N^{Cq}\zeta\) by (2.2). So \(|c'''|\le\omega^{-1}d^{1/2}(1+N^{Cq})\zeta\), and \(\operatorname{dist}(c,K')\le|c-c'|+|c'''|\le N^{C_4q}\zeta\). This proves Claim 2.

**All stages.** We start with \(K_0=\mathbb R^q\), \(d_0=q\), and apply Claim 2 for \(\sigma=1,2,\dots,\sigma_*\) with \(K=K_{\sigma-1}\), and put \(K_\sigma=K'\); if \(K_{\sigma-1}=\{0\}\), we put \(K_\sigma=\{0\}\). So \(K_\sigma\) is always defined, and it is determined by \(v_1,\dots,v_{2q\sigma-1}\). Say that stage \(\sigma\) fails if \(K_{\sigma-1}\ne\{0\}\) and the exceptional event of Claim 2 occurs. For each \(\sigma\) this has probability at most \(N^{-(A_1+1)q}\), also conditionally on \(v_1,\dots,v_{2q(\sigma-1)}\). So with probability at least \(1-\sigma_*N^{-(A_1+1)q}\ge1-N^{-A_1q}\) no stage fails (\(\sigma_*\le q\le N^q\)). Then \(\dim K_{\sigma_*}\le q\,2^{-\sigma_*}<1\), so \(K_{\sigma_*}=\{0\}\). Suppose that \(|c|=1\) and \(|\langle r(j),c\rangle|\le\eta_q\) for \(1\le j\le J_q\). By induction, with \(\zeta=N^{C_4q(\sigma-1)}\eta_q\) in stage \(\sigma\), \(\operatorname{dist}(c,K_\sigma)\le N^{C_4q\sigma}\eta_q\). For \(\sigma=\sigma_*\) this says \(1\le N^{C_4q\sigma_*}\eta_q\). This is impossible if \(C_2>C_4\). \(\square\)

## 3. Proof of Proposition 1

We use the conventions of 1.1. For an interval \(\Lambda'\subset\Lambda\) let \(\sigma(H_{\Lambda'})\) be the set of the eigenvalues of \(H_{\Lambda'}\); they are simple. Three facts are taken from [G]; for \(D=1\) they hold for every hopping.

- *Wegner and Minami* [G, (2.5), (2.6)]: \(\mathbb P(\sigma(H_{\Lambda'})\cap I\ne\emptyset)\le\rho_0|I|\,|\Lambda'|\) for every interval \(I\), and \(\mathbb P(H_{\Lambda'}\text{ has two eigenvalues with distance}<\gamma)\le CN^2\gamma\) for \(0<\gamma\le1\); \(C\) depends only on \(B\) and \(\rho_0\), and not on the interval \(\Lambda'\).
- *Localization* [G, Proposition 1(a)] (method of Kunz and Souillard): there are \(g\in(0,1]\) and \(C_{\rm loc}\), which depend only on \(\rho\) and the hopping, and not on \(\Lambda\), such that \(Q(x,y)=\sum_i|\varphi_i(x)||\varphi_i(y)|\) satisfies \(\mathbb E\,Q(x,y)\le C_{\rm loc}e^{-g|x-y|}\) for \(x,y\in\Lambda\).

**3.1 Parameters.** Let \(A\ge1\), \(m\ge2\), and

\[ a=A+6,\quad\gamma=N^{-a},\quad A_1=A+5,\quad\sigma_m=\lfloor\log_2m\rfloor+1,\quad J=2m\sigma_m,\quad\eta=N^{-C_2m\sigma_m}, \]

with \(C_2=C_2(A_1,a,B,\rho_0)\) from Lemma 2. Further, with a constant \(C_7\) to be chosen,

\[ \ell=\lceil C_7\,m\sigma_m\log N\rceil,\qquad\zeta=N^{A+5}e^{-g\ell},\qquad\kappa_1=\frac{\gamma^2}{18N}\,D_0^{-2(\ell+J)}\,\eta . \]

We choose \(C_7\) so large that for \(m\le N\) and large \(N\)

\[ \zeta\le\tfrac18\gamma,\qquad N\zeta^2\le\tfrac14,\qquad60\,m^{1/2}J\,D_0^{2J}\gamma^{-3}\zeta\le\tfrac12\eta . \tag{3.1}\]

This is possible, because \(J\le Cm\sigma_m\) and \(\log\frac1\eta\le Cm\sigma_m\log N\). Then \(\log\frac1{\kappa_1}\le Cm\sigma_m\log N\le Cm\log m\,\log R\). If \(C_*\) is large, the hypothesis \(R\ge C_*m\log m\,\log R\) gives

\[ \ell+J+2\le\tfrac R2,\qquad m\le N,\qquad N\ge C , \tag{3.2}\]

and \(\kappa\le R^{-C_*m\log m}\) gives

\[ \kappa\le\kappa_1^2\,N^{-(3m+A+a+4)} . \tag{3.3}\]

**3.2 Events.** For \(k\in\mathbb Z^N\) let \(f_k=\sum_ik_iE_i\) and \(\alpha_k(x)=\sum_ik_i\varphi_i(x)^2\). For \(-R\le z\le R-J-1\) let \(\Lambda_z^-=\{-R,\dots,z\}\), \(I_z=\{z+1,\dots,z+J\}\), \(\Lambda_z^+=\{z+J+1,\dots,R\}\), and

\[ G_z(E)=\bigl\langle\delta_{z+J+1},(H_{\Lambda_z^+}-E)^{-1}\delta_{z+J+1}\bigr\rangle . \]

Consider the following properties.

- (E1) For \(\Lambda'=\Lambda\) and for \(\Lambda'=\Lambda_z^-\), all \(z\), different eigenvalues of \(H_{\Lambda'}\) have distance at least \(\gamma\).
- (E2) For all \(z\) the sets \(\sigma(H_{\Lambda_z^-})\) and \(\sigma(H_{\Lambda_z^+})\) have distance at least \(\gamma\).
- (E3) \(|\varphi_i(x)||\varphi_i(y)|\le N^{A+4}e^{-g|x-y|}\) for all \(i\) and all \(x,y\in\Lambda\).
- (E4) There are no \(k\in\mathbb Z^N\), \(0<|k|_1\le m\), and \(x\in\Lambda\) with \(|f_k|\le\kappa\) and \(|\alpha_k(x)|\ge\kappa_1\).
- (E5) (E2) holds, and there are no \(z\), \(q\in\{1,\dots,m\}\), different \(e_1,\dots,e_q\in\sigma(H_{\Lambda_z^-})\) and \(c\in\mathbb R^q\), \(|c|=1\), with \(\bigl|\sum_ic_i\psi_i(j)^2\bigr|\le\eta\) for all \(1\le j\le J\). Here \(\psi_i\) is defined by (2.1) with \(v_j=V_{z+J+1-j}\) and \(M_i=-G_z(e_i)\).

*(E1), (E2), (E3).* By Minami's estimate (E1) fails with probability at most \(CN^3\gamma\). For fixed \(z\) the operators \(H_{\Lambda_z^-}\) and \(H_{\Lambda_z^+}\) are independent; by Wegner's estimate for the second one, given the first one, (E2) fails with probability at most \(N\cdot N\cdot2\gamma\rho_0N\). By Chebyshev's inequality (E3) fails with probability at most \(N^2C_{\rm loc}N^{-A-4}\). Together this is at most \(CN^{-A-2}\).

*(E4), if (E1) holds.* Fix \(k\), \(x\) and all \(V_y\), \(y\ne x\), and vary \(v=V_x\in[-B,B]\). For every \(v\in\mathbb R\) the spectrum of \(H\) is simple; so \(E_i\) (in increasing order) and \(\varphi_i(x)^2\) are real analytic functions of \(v\). First and second order perturbation theory give

\[ \partial_vE_i=\varphi_i(x)^2\in[0,1],\qquad\partial_v^2E_i=2\sum_{j\ne i}\frac{\varphi_i(x)^2\varphi_j(x)^2}{E_i-E_j},\qquad\partial_vf_k=\alpha_k(x). \]

Let \(Z\) be the set of all \(v\) for which the eigenvalues of \(H\) have mutual distances at least \(\gamma\), \(|f_k|\le\kappa\) and \(|\alpha_k(x)|\ge\kappa_1\). Let \(v_0\in Z\) and \(\eta_0=\kappa_1\gamma/(8m)\). For \(|v-v_0|\le\eta_0\) the distances of the eigenvalues are at least \(\gamma/2\), because the difference of two of them has a derivative in \([-1,1]\). So \(|\partial_v^2f_k|\le4m/\gamma\) there, and \(\partial_vf_k\) has constant sign and modulus at least \(\kappa_1/2\). Hence \(\{|f_k|\le\kappa\}\cap[v_0-\eta_0,v_0+\eta_0]\) lies in an interval of length \(4\kappa/\kappa_1\). Divide \([-B,B]\) into at most \(2B/\eta_0+1\) intervals of length at most \(\eta_0\). Each of them contains a part of \(Z\) of measure at most \(4\kappa/\kappa_1\). So \(|Z|\le(2B/\eta_0+1)4\kappa/\kappa_1\le Cm\,\kappa\,\kappa_1^{-2}\gamma^{-1}\). There are \(N\) points \(x\) and at most \((2N+1)^m\le N^{2m}\) vectors \(k\). So by (3.3) the probability that (E1) holds and (E4) does not is at most \(CN^{2m+3}\kappa\kappa_1^{-2}N^{a}\le N^{-A-1/2}\).

*(E5), if (E1) and (E2) hold.* Fix \(z\) and all \(V_x\) with \(x\notin I_z\). Then \(\sigma(H_{\Lambda_z^-})\) and the function \(G_z\) are fixed. Let \(q\le m\), and let \(e_1,\dots,e_q\in\sigma(H_{\Lambda_z^-})\) be different. If (E1) and (E2) hold, these numbers have mutual distances at least \(\gamma\), and \(|M_i|=|G_z(e_i)|\le1/\gamma\). (Only the part of (E1) for \(\Lambda_z^-\) and the part of (E2) for this \(z\) are used here, and both are determined by the \(V_x\) with \(x\notin I_z\).) The variables \(v_j=V_{z+J+1-j}\), \(1\le j\le J\), are independent of what is fixed. Since \(J\ge J_q\) and \(\eta\le\eta_q\), Lemma 2 says that a vector \(c\) as in (E5) exists with conditional probability at most \(N^{-A_1q}\). There are at most \(N\) numbers \(z\), and for given \(z\) and \(q\) at most \(N^q\) choices for the positions of \(e_1,\dots,e_q\) in the increasing order of \(\sigma(H_{\Lambda_z^-})\). If the positions are given, then \(e_1,\dots,e_q\) and \(M_1,\dots,M_q\) are fixed numbers under the conditioning, as Lemma 2 requires. So the probability that (E1), (E2) hold and (E5) does not is at most \(N\sum_{q\ge1}N^{q-A_1q}\le2N^{2-A_1}=2N^{-A-3}\).

So with probability at least \(1-CN^{-A-1/2}\ge1-R^{-A}\) all of (E1)–(E5) hold.

**3.3 The deterministic part.** *Suppose that (E1)–(E5) hold. Then \(|f_k|>\kappa\) for all \(k\) with \(0<|k|_1\le m\) and \(|x_i|\le\frac R2\) on \(\operatorname{supp}k\).* (This is (0.1).)

Suppose that \(k\) is a counterexample. By (E4), \(|\alpha_k(x)|<\kappa_1\) for all \(x\in\Lambda\). Let \(S=\operatorname{supp}k\), \(q=|S|\in\{1,\dots,m\}\), let \(x_*\) be the largest of the centres \(x_i\), \(i\in S\), attained for \(i_*\in S\), and \(z=x_*+\ell\). By (3.2), \(z+J+2\le R\). We write \(\Lambda^\pm,G\) for \(\Lambda_z^\pm,G_z\).

*(a) Decay.* \(|\varphi_i(x_i)|\ge N^{-1/2}\), so by (E3) \(|\varphi_i(x)|\le N^{A+5}e^{-g(x-x_i)}\le\zeta\) for all \(i\in S\) and \(x\ge z\).

*(b) Energies.* Let \(i\in S\), and let \(\varphi_i^-\) be the restriction of \(\varphi_i\) to \(\Lambda^-\). Then \((H_{\Lambda^-}-E_i)\varphi_i^-=-\varphi_i(z+1)\delta_z\) has norm at most \(\zeta\), and \(\|\varphi_i^-\|^2\ge1-N\zeta^2\ge\frac34\). So there is \(e_i\in\sigma(H_{\Lambda^-})\) with \(|E_i-e_i|\le2\zeta\). By (E1), for different \(i,j\in S\), \(|E_i-E_j|\ge\gamma>4\zeta\), so \(e_i\ne e_j\).

*(c) The other side.* By (E2), \(e_i\) has distance at least \(\gamma\), and \(E_i\) has distance at least \(\gamma-2\zeta\ge\frac\gamma2\), from \(\sigma(H_{\Lambda^+})\). The restriction of \(\varphi_i\) to \(\Lambda^+\) satisfies \((H_{\Lambda^+}-E_i)\varphi_i=-\varphi_i(z+J)\delta_{z+J+1}\). Hence

\[ \varphi_i(z+J+1)=M_i'\,\varphi_i(z+J),\qquad M_i'=-G(E_i),\quad|M_i'|\le\tfrac2\gamma . \]

So \(\varphi_i(z+J)\ne0\), because otherwise \(\varphi_i=0\) by (1.1). With \(M_i=-G(e_i)\) we have \(|M_i-M_i'|\le|E_i-e_i|\,\frac1\gamma\cdot\frac2\gamma\le4\zeta\gamma^{-2}\) by the resolvent identity.

*(d) The solutions on \(I_z\).* Let \(\psi_i'\) be defined by (2.1) with \(E_i,M_i'\) in place of \(e_i,M_i\), and with \(v_j=V_{z+J+1-j}\). By (1.1),

\[ \varphi_i(z+J+1-j)=\varphi_i(z+J)\,\psi_i'(j)\qquad(0\le j\le J+1). \]

So with \(c_i'=k_i\varphi_i(z+J)^2\)

\[ \Bigl|\sum_{i\in S}c_i'\,\psi_i'(j)^2\Bigr|=|\alpha_k(z+J+1-j)|<\kappa_1\qquad(1\le j\le J). \tag{3.4}\]

*(e) A lower bound for \(c'\).* The vector \((\varphi_{i_*}(x_*),\varphi_{i_*}(x_*+1))\) has norm at least \(N^{-1/2}\), and by (1.1) it is obtained from \((\varphi_{i_*}(z+J),\varphi_{i_*}(z+J+1))\) by \(\ell+J\) matrices with norm at most \(D_0\). So \(N^{-1/2}\le D_0^{\ell+J}(1+\frac2\gamma)|\varphi_{i_*}(z+J)|\), and

\[ |c'|\ge\varphi_{i_*}(z+J)^2\ge\frac{\gamma^2}{9N}\,D_0^{-2(\ell+J)} . \tag{3.5}\]

*(f) \(\psi_i'\) and \(\psi_i\).* Let \(\psi_i\) be as in (E5), and \(W(j)=(\psi_i(j+1),\psi_i(j))\), \(W'(j)=(\psi_i'(j+1),\psi_i'(j))\). Then \(|W(0)-W'(0)|\le4\zeta\gamma^{-2}\), \(|W'(j)|\le\frac3\gamma D_0^j\), and \(|W(j)-W'(j)|\le D_0|W(j-1)-W'(j-1)|+2\zeta|W'(j-1)|\) for \(j\ge1\). By induction \(|W(j)-W'(j)|\le D_0^j(4\zeta\gamma^{-2}+6j\zeta\gamma^{-1})\le10J\,D_0^J\zeta\gamma^{-2}\) for \(j\le J\). Hence for \(1\le j\le J\)

\[ |\psi_i(j)^2-\psi_i'(j)^2|\le10JD_0^J\zeta\gamma^{-2}\cdot\frac6\gamma D_0^J=60\,J\,D_0^{2J}\gamma^{-3}\zeta . \]

*(g) The contradiction.* Let \(c=c'/|c'|\). By (3.4), (3.5), (f) and (3.1), for \(1\le j\le J\)

\[ \Bigl|\sum_{i\in S}c_i\psi_i(j)^2\Bigr|\le\frac{\kappa_1}{|c'|}+q^{1/2}\cdot60\,J\,D_0^{2J}\gamma^{-3}\zeta\le\tfrac12\eta+\tfrac12\eta=\eta . \]

The numbers \(e_i\), \(i\in S\), are different elements of \(\sigma(H_{\Lambda^-})\). This contradicts (E5). \(\square\)

**3.4 A variant for \(m\le\log R\).** *Proposition 1 is also true with the conditions \(R\ge C_*(m^2+m\log R)\) and \(0<\kappa\le\exp\bigl(-C_*(m^2+m\log R)\bigr)\) in place of \(R\ge C_*m\log m\,\log R\) and \(\kappa\le R^{-C_*m\log m}\).* (This was found by the auditor of the first version of this note. It is not used in Section 4, where \(\log R\) is of the size of \(\log m\).)

*Proof.* First, *Lemma 2 is true with \(J_q'=16q^2\) and \(\eta_q'=\exp(-C_2(q^2+q\log N))\) in place of \(J_q\) and \(\eta_q\).* With \(J_q'\) in place of \(J_q\) the bounds in (2.2) are \(N^{-C}e^{-Cq^2}\) and \(N^{C}e^{Cq^2}\). Let \(c\) be a fixed unit vector. In the proof of Claim 1 take \(K=\mathbb Rc\), \(d=1\), and \(y=2q(\sigma-1)\) with \(1\le\sigma\le8q\). It shows that there is an \(\mathcal F\)-measurable \(s_1\in\{0,\dots,q-1\}\) such that the polynomial \(\langle r(y+2s_1+2),c\rangle\), which has degree at most 2 in each of the variables \(v_{y+1},\dots,v_{y+2q-1}\), satisfies \(\sup|\langle r(y+2s_1+2),c\rangle|\ge\Sigma':=N^{-C_3'q}e^{-C_3'q^2}\). By 1.3 its modulus is at most \(\delta\Sigma'\) with conditional probability at most \(C_1^{2q}\delta^{1/4}\). There are \(8q\) blocks, so

\[ \mathbb P\bigl(|\langle r(j),c\rangle|\le\delta\Sigma'\text{ for all }1\le j\le16q^2\bigr)\le\bigl(C_1^{2q}\delta^{1/4}\bigr)^{8q}=C_1^{16q^2}\delta^{2q}. \]

There is \(C\) such that, if \(c,c'\) are unit vectors with \(|c-c'|\le\tfrac12\delta\Sigma'N^{-C}e^{-Cq^2}\), then \(|\langle r(j),c-c'\rangle|\le\frac12\delta\Sigma'\) for \(1\le j\le16q^2\). The unit sphere contains a net with this mesh and at most \((N^{Cq}e^{Cq^2}\delta^{-1})^q\) points. So the probability that some unit vector \(c\) satisfies \(|\langle r(j),c\rangle|\le\frac12\delta\Sigma'\) for all \(1\le j\le16q^2\) is at most \(N^{Cq^2}e^{Cq^3}C_1^{16q^2}\delta^q\). For \(\delta=N^{-C'q}e^{-C'q^2}\) with a large \(C'\) and for \(N\ge C\) this is at most \(N^{-A_1q}\), and \(\frac12\delta\Sigma'\ge\eta_q'\) if \(C_2\) is large.

Now repeat Sections 3.1 to 3.3 with \(J=16m^2\), \(\eta=\exp(-C_2(m^2+m\log N))\) and \(\ell=\lceil C_7(m^2+m\log N)\rceil\); the other definitions do not change. If \(C_7\) is large, (3.1) holds, because \(J\) and \(\log\frac1\eta\) are at most \(C(m^2+m\log N)\). So \(\log\frac1{\kappa_1}\le C(m^2+m\log R)\), and (3.2), (3.3) follow from the new conditions on \(R\) and \(\kappa\), if \(C_*\) is large. In (E5) we have \(J\ge J_q'\) and \(\eta\le\eta_q'\) for \(q\le m\). Nothing else changes. \(\square\)

## 4. Proof of Theorems 1, 2 and 3

In this section \(D=1\). As in [G, Section 1] and [M, Section 1] we may assume \(\varepsilon=1\) (with \(V/\varepsilon\) in place of \(V\)). In [G], and in [M] in case (B), small denominators are estimated by [G, Proposition 2], where \(\log\frac1\kappa\) is of the order \(m^2\log R\). This estimate enters the proofs only through the choice of the order \(K\) of the perturbative scheme and through the sizes of the other parameters, which depend on \(K\). With Proposition 1 we can take \(K\) of the order \(L/(\log L)^2\). We go through the places where the sizes of the parameters are used; those that need no new argument are listed at the end of 4.2. Everything else in the two proofs remains as it is.

**4.1 Theorem 1: changes in [G, Section 7].** Let \(L=\log\frac1\mu\). In [G, (7.1)] only the definition of \(K\) is changed:

\[ \begin{gathered} K=\Bigl\lfloor\frac{c_0L}{(\log L)^2}\Bigr\rfloor,\quad m=2pK+2,\quad\kappa=\mu^{1/4},\quad\theta=\mu^{K\lceil\log L\rceil},\quad r=\Bigl\lceil\frac2g\log\frac1\theta\Bigr\rceil,\\ R=8(K+1)r,\quad\gamma_0=R^{-10},\quad\ell=40R\lceil L^2\rceil,\quad T=\tfrac18\mu^{-K/4},\end{gathered} \tag{4.1}\]

with \(c_0=1/(48\,p\,C_*)\), where \(C_*\) is the constant of Proposition 1 for \(A=5\). For small \(\mu\) we have \(K\ge9\), \(m\le4pK\le L\), \(R\le(1+o(1))\frac{16c_0^2}g\frac{L^3}{(\log L)^3}\), hence \(\log m\le\log L\), \(\log R\le3\log L\), and instead of [G, (7.2)]

\[ \tfrac L4\le R\le\tfrac1{10}L^3,\qquad\tfrac\ell8+2r+R+2\le L^5,\qquad C_*\,m\log m\,\log R\le12\,p\,C_*c_0L=\tfrac L4 . \tag{4.2}\]

- *[G, Lemma 9].* (i) By (4.2), \(R\ge\frac L4\ge C_*m\log m\log R\) and \(\kappa=e^{-L/4}\le R^{-C_*m\log m}\). So by Proposition 1 with \(A=5\) the property (G2) in the definition of a good point fails with probability at most \(R^{-5}\); the rest is unchanged. (ii) The proof uses only \(L^2\le16R^2\), and this follows from \(R\ge\frac L4\). (iii) is unchanged.
- *[G, Lemma 10].* The proof uses \(K\ge9\), \(m\le L\), \(\theta\le\mu^K\), and that \(\gamma_0\) is at least a negative power of \(L\); now \(\gamma_0\ge L^{-30}\). The statement is unchanged.
- *[G, Section 7.2].* Again \(K_j\) is non-decreasing for large \(j\), because \(x(\log x)^{-2}\) is increasing for \(x\ge e^2\). So \(T_{j+1}\ge2T_j\), and \(T_j\ge\mu_j^{-2}\) because \(K_j\ge9\). Now \(\log T_j\le\frac14K_jL_j\le CL_j^2/(\log L_j)^2\) and \(\ell_j\le8L_j^5\). As before \(\log\frac1{\theta_j}\ge4\lceil\log L_j\rceil\log T_j\). Moreover \(L_j^2\ge c(\log L_j)^2\log T_j\). So [G, (7.3)] is true: \(\mathbb P(\mathfrak B_j)\le CT_j^4(\ell_j^{5/2}\theta_j+e^{-L_j^2})\le T_j^{-q}\le2^{-j}\) for every \(q\) and \(j\ge j(q,p)\). The set \(\Omega_0\) is defined as before, with the new parameters.
- *[G, Section 7.3].* The proof uses \(K\ge9\), \(\ell\le\frac12T^2\), \(n\le\mu^{-1/(32(p+1))}\), and [G, Lemma 10]. Now \(n=2\ell+1\le CL^5\). So [G, Lemma 11] is true: if \(\mathfrak B_j\) does not occur and \(j\ge j_1\), then \(M(t)\ge\mu_j^2=2^{-2j}\) for \(0\le t\le T_j\).
- *[G, Section 7.4].* For \(t\ge t^*\) let \(j\) be the smallest number \(\ge j_2\) with \(T_j\ge t\). As there, \(\log t\ge\log T_{j-1}\), and now \(\log T_{j-1}\ge c\,j^2/(\log j)^2\). For large \(j\) the right-hand side is at least \(j\), so \(\log j\le\log\log t\) and \(j\le C(\log t)^{1/2}\log\log t\). Hence \(M(t)\ge2^{-2j}\ge\exp(-C(\log t)^{1/2}\log\log t)\). The proof that \(t^*\) has finite moments is unchanged; it uses (7.3), \(T_{j+1}\ge2T_j\), and \(T_{j+1}\le T_j^2\) for large \(j\).

The assertion about \(P(t)\) follows from \(\sum_x|u|^4\ge M(t)^2\). This proves Theorem 1. \(\square\)

**4.2 Theorem 2: changes in [G, Section 8.1].** We use (4.1) with \(\mu=s\). Since \(\ell\le8L^5\), the box in [G, Section 8.1] still has \(n\le2s^{-c}+2\ell+1\le\mu^{-1/(32(p+1))}\) points, if \(c\) and \(s\) are small. The probability of the exceptional event is at most \(\mu^{-1}(C_{\rm loc}e^{-KL\log L}+e^{-L^2})\), and \(KL\log L\ge\frac{c_0}2L^2/\log L\). So it is at most \(1/\mathcal T(s)\) with \(\mathcal T(s)=\exp(cL^2/(\log L)^2)\), if \(c\) is small. By (4.2), \(W'=\lfloor\ell/8\rfloor+2r+1\le L^5=W(s)\). Finally \(\varepsilon\mathcal T(s)\le T\) for small \(c\) and small \(s\), because \(\log T=\frac14KL-\log8\ge\frac{c_0}8L^2/(\log L)^2\). Everything else is unchanged. \(\square\)

The proof of the almost sure form [G, Corollary B] in [G, Section 8.2] uses Theorem B only at the scales \(s=2^{-j}\), and \(\log2^j=\frac1p\log\frac1{|\lambda|}+O(1)\). So for \(D=1\) it holds with \((\log\frac1{|\lambda|})^5\) in place of \((\log\frac1{|\lambda|})^4\) and with the time \(\exp\bigl(c(\log\frac1{|\lambda|})^2(\log\log\frac1{|\lambda|})^{-2}\bigr)\).

Sizes are also used at the following places of [G]; no new argument is needed. *Lemmas 6 and 8:* \(R-2Kr\ge r\) and \((2K+1)r\le\frac R2\), which follow from \(R=8(K+1)r\) for every \(K\). *Lemma 7:* \(\ell\ge8(2R+1)\). *Lemma 10, last term:* \(T K n^{p+3}\theta\) is smaller than every fixed power of \(\mu\) for small \(\mu\), because \(K\to\infty\). *Section 7.3:* \(r+1\le T^4\), \(r+2+\lfloor\frac\ell8\rfloor+R\le\ell\), \(n\mu\le\frac18\) and \(\theta(n\nu)^{1/2}\le(1-2^{-1/2})\mu^{1/2}\). *Section 8.1:* \(6n^{3/2}\theta\le\frac34\mu^{p+1/2}\), because \(K\to\infty\). *Section 8.2:* \(\sum_j1/\mathcal T(2^{-j})<\infty\).

**4.3 Theorem 3: changes in [M].** Let now \(L=\log\frac1s\). In [M] the parameters enter only through [M, Proposition 1], that is, through the list [M, (1.2)]. We replace it by

\[ \kappa=s^{1/4},\quad\gamma_0=n^{-4},\quad\theta=s^{K+2},\quad R\ge(2K+2)r,\quad R\le L^3,\quad p_0\le R^{-3/2},\quad KL\ge c\,\Theta(s),\quad\Theta(s)=\frac{L^2}{(\log L)^2} , \tag{4.3}\]

and \(K\to\infty\), \(R\to\infty\) as \(s\to0\).

*Proof of (4.3).* Take \(K=\lfloor c_0L/(\log L)^2\rfloor\), \(r=\lceil\frac2g\log\frac1\theta\rceil\), \(R=8(K+1)r\), with \(c_0=1/(48pC_*)\) and the constant \(C_*\) of Proposition 1 for \(A=2\). For small \(s\) we have \(K\ge3\), \(m=2pK+2\le4pK\le L\) and \(\frac{16}gK^2L\le R\le\frac{40}gK^2L\le L^3\). So \(C_*m\log m\log R\le12pC_*c_0L=\frac L4=\log\frac1\kappa\), and \(R\ge\frac L4\). By Proposition 1 the condition (N) in the definition of a good point in [M], even for all \(k\) with \(|x_i-b|\le\frac R2\) on the support, fails with probability at most \(R^{-2}\); note \((2K+1)r\le\frac R2\). The conditions (L) and (G) are treated as in case (B) there. So \(p_0\le CR^{-2}\le R^{-3/2}\). \(\square\)

In [M] the bound \(R\le L^2\) is used at the following places.

- *After [M, (4.5)] and at the end of [M, Section 5]:* there \(CR^{6}\le L^{13}\) becomes \(CR^{6}\le L^{19}\). So [M, (4.6)] holds with \(q\,L^{19}\) in place of \(q\,L^{13}\). The term \(C_D(R+1)\) at the end of [M, Section 5] is now at most \(L^4\).
- *[M, 4.3]:* now \(X_*\le(k+3)(2R+1)\le(4L^2+4)(2L^3+1)\le L^6\). So the statement for a fixed scale holds with \(C_0=20\).
- *[M, 4.4]:* now \(2R_i+1\le3i^3\). Define \(C_V=\sup_{i\ge i_0}(X_*^{(i)}-i^6)_+\). By [M, Lemma 2] with \(k=\lfloor(y+i^6)/(2R_i+1)\rfloor-3\) and

\[ \frac{y+i^6}{3i^3}=\frac13\Bigl(\frac y{i^3}+i^3\Bigr)\ge\frac13\sqrt y+\frac16i^3 \]

we get \(\mathbb P(C_V>y)\le Ce^{-\sqrt y/3}\) as before. The number \(i^5\) is replaced by \(i^6\) in 4.4 and at the end of [M, Section 5]. If \(s_{i+1}<s\le s_i\), then \(L-\log2\le\log\frac1{s_i}\le L\), so \(\Theta(s_i)\ge\frac13\Theta(s)\) for small \(s\), and \(v_c(s_i)\le v_{c/3}(s)\) as before.

In [M, (4.2)] it is only used that \(R\) and \(K\) are bounded by powers of \(L\), and for [M, Lemma 2] that \((6R+3)p_0\to0\).

The reduction to \(\varepsilon=1\) in [M, Section 1] changes \(\log\frac1s\) by an additive constant, so \(\Theta(s)\) changes by a factor that tends to 1 as \(s\to0\). [M, Lemmas 1 and 2], the proofs of the corollaries and, apart from the numbers named above, the proof of [M, Theorem 2] do not change. This proves Theorem 3. For the last formula take \(q=2\), \(d_0=0\), \(C_D=10\) in [M, Theorem 1] (that is, [M, Corollary 1]). \(\square\)

## 5. Limits, scope, credits

**5.1 Proposition 1 is almost optimal.** *Let \(A\ge1\). There are \(c>0\) and \(C<\infty\), which depend only on \(A,\varepsilon,\rho\), such that for \(R\ge C\) and \(2\le m\le R/C\), with probability at least \(1-R^{-A}\), there is \(k\) with \(0<|k|_1\le m\), \(|x_i-b|\le\frac R2\) on \(\operatorname{supp}k\), and \(\bigl|\sum_ik_iE_i\bigr|\le\exp\bigl(-c\,m\log\frac Rm\bigr)\).*

*Proof.* We may assume \(\varepsilon=1\), \(b=0\). Suppose that (E3) of Section 3.2 holds, which is the case with probability at least \(1-CN^{-A-2}\). If \(|x|\le\frac R3\) and \(|x_i|>\frac R2\), then \(|\varphi_i(x)|\le N^{A+5}e^{-gR/6}\). So \(\sum_{|x|\le R/3}\sum_{i:|x_i|>R/2}\varphi_i(x)^2\le1\) for large \(R\). As \(\sum_i\varphi_i(x)^2=1\) for each \(x\), the number of the modes with \(|x_i|\le\frac R2\) is at least \(\sum_{|x|\le R/3}\sum_{i:|x_i|\le R/2}\varphi_i(x)^2\ge\frac{2R}3-2\ge\frac R4\). Let \(h=\lfloor\frac m2\rfloor\ge\frac m3\). There are at least \((R/(4h))^h\ge(R/(2m))^h\) sets of \(h\) such modes, and for each of them the sum of the \(h\) eigenvalues lies in \([-hB_2,hB_2]\). So two of these sums differ by at most \(2hB_2\bigl((R/(2m))^h-1\bigr)^{-1}\le\exp(-c\,m\log\frac Rm)\), if \(R/m\) is large. The difference of the two indicator vectors is the vector \(k\). \(\square\)

So for \(m\le R^{1/2}\) the number \(\log\frac1\kappa\) in Proposition 1 has to be at least \(c\,m\log R\), and \(C_*m\log m\,\log R\) is enough. The factor \(\log m\) comes from the number of halving steps in Lemma 2. If \(\log R\ge m\), it can be removed: then the condition in Section 3.4 is \(\log\frac1\kappa\ge2C_*\,m\log R\). I do not know whether it can be removed if \(R\) is of the size of a power of \(m\), as in Section 4.

*Consequence for the equation (informal).* The schemes of [G] and [M] with the order \(K\) need \(\log\frac1\kappa\le CL\) for \(m\approx2pK\), where \(e^{-L}\) is the size of the maximum. They work in a box of radius \(R\ge2Kr\). The length \(r\) has to satisfy \(r\ge c\log\frac1\theta\ge c'KL\), because the eigenfunctions do not decay faster than exponentially, and the remainder has to be of the size \(\theta\le e^{-c''KL}\). So \(R/m\ge cKL\ge cL\), and by 5.1 \(\log\frac1\kappa\ge c\,m\log\frac Rm\ge c'K\log L\). Hence \(K\le CL/\log L\), see also [M, Section 7.2]. This gives the last column of the table in Section 0. So Theorems 1 to 3 are, up to powers of \(\log L\), the best that this scheme can give, as long as the small denominators are estimated by the smallest one among all \(k\).

**5.2 What this does and does not settle.**

*Settled*, for \(D=1\), every hopping \(\varepsilon\neq0\) and every bounded density of compact support:

- for almost every \(V\), all \(\lambda\), \(p\) and all data \(u(0)\ne0\) in \(\ell^2(\mathbb Z)\), the maximum satisfies \(M(t)\ge\exp(-C(\log t)^{1/2}\log\log t)\) for large \(t\), and the participation number is at most \(\nu^2\exp(2C(\log t)^{1/2}\log\log t)\) (Theorem 1);
- for small \(s=|\lambda|^{1/p}\nu\) the norm outside a ball is controlled up to times \(\exp(c(\log\frac1s)^2/(\log\log\frac1s)^2)\), for each \(s\) with a probability close to 1 (Theorem 2); for almost every \(V\) and for all times the moments, and the radius of a ball outside of which the norm stays small, grow at most linearly in \(t\), with the speed \(\exp(-c(\log\frac1s)^2/(\log\log\frac1s)^2)\) (Theorem 3).

*Not settled:*

- whether the maximum stays away from 0, and whether \(\mathcal D(t)=\nu^{1/2}X_2(t)\) is \(o(t)\) for all data; see the discussions in [G, 9.2] and [M, Section 7];
- dimension \(D\ge2\): the proof of Proposition 1 uses the transfer matrices of the one-dimensional equation. For \(D\ge2\) the results of [G] and [M] are not changed by this note (better exponents are now in `NOTE-HIGHER-DIMENSIONS.md`);
- potentials without a bounded density, or with unbounded support;
- the factor \(\log m\) in Proposition 1, if \(\log R\) is smaller than \(m\) (see Sections 3.4 and 5.1). (For this point, and for the previous one if the distribution is Hölder continuous, see now `NOTE-SHARP-DENOMINATORS.md`.)

**5.3 Credits.** *The scheme* and the way in which it gives a lower bound for the maximum are due to De Roeck, Giacomin, Hannani and Huveneers [DGHH], after Huveneers [Huv] and De Roeck, Huveneers and Prośniak [DHP]; see [G, 9.3] and [M, 7.3], also for what was known about the nonlinear equation. In particular, for small hopping, \(p=1\) and \(V_x\) uniform on \([0,1]\), Mi, Sun, Wang and Zhao [MSWZ, Theorem 1.1] control the second moment up to the time \(\exp(|\ln\epsilon|^2/(6000\ln|\ln\epsilon|))\), where \(\epsilon\) is the sum of the hopping and of the coefficient of the nonlinear term. This is longer than \(\mathcal T(s)\) by one power of \(\log\log\) in the exponent. For the norm outside a ball a time of the same form was obtained before by Cong, Shi and Zhang [CSZ, Theorem 1.2]. Theorems 2 and 3 treat every fixed hopping. For the chain of [DGHH], where neighbours are coupled only by a quartic term and the frequencies are the random variables themselves, the small denominators are elementary, and the bound for the maximum is \(\exp(-2(\log t)^{3/4})\).

*Combinations of eigenvalues.* The question was raised by Aizenman and Warzel [AW] and by Fishman, Krivolapov and Soffer [FKS1]; the known results are described in [G, 9.3]. The derivative at a site beyond all centres is used already in [FKS1, (10) and Corollary 3]. Aizenman and Warzel ask, after their Theorem 3.1, whether overlapping eigenfunctions typically have distinguishable profiles; Lemma 2 is related to this question. At fixed hopping, Liu and Wang [LW, Theorems 2.1 and 2.5] treat a fixed number of eigenvalues with far separated centres together with at most two more eigenvalues, and Li, Pham, Pham and Shen [LPPS, Theorem 1.10] prove, without a rate, that \(\sum_jc_jE_j\) has an absolutely continuous distribution if the \(c_j\) are not all equal. For two eigenvalues in dimension one, Klopp [Kl, Lemma 2.4(2)] shows that a small gradient of the difference forces many independent conditions on the potential. The first part of the proof here (either one derivative is not small, or all are small on a long interval, which is unlikely) follows this idea. Two-eigenvalue estimates are due to Minami; the proof in [G] is that of Combes, Germinet and Klein [CGK]. Localization in dimension one is due to Kunz and Souillard, and the form used here is proved in [G, Section 3.2]. The inequality 1.2(a) is a weak form of the Remez inequality, and the ordering in 1.4 is that of Leja.

*New, as far as I could find:* Proposition 1; the treatment of all vectors \(c\) at the same time by halving the space of the possible vectors (Lemma 2); the resulting exponents in Theorems 1 to 3. (An auditor of this note remarked that in the proof of Lemma 2 one can use the Gram determinant of all \(q\) rows, which by the formula of Cauchy and Binet is the sum of the squares of the minors \(\mathfrak D\); then no rows have to be chosen.)

**References.** All were read at the places cited.

- [AW] M. Aizenman, S. Warzel, *On the joint distribution of energy levels of random Schrödinger operators*, arXiv:0804.4231v2 (4 November 2008); J. Phys. A 42 (2009) 045201. Sections 1 and 3.
- [CGK] J.-M. Combes, F. Germinet, A. Klein, *Generalized eigenvalue-counting estimates for the Anderson model*, arXiv:0804.3202v3 (19 March 2009); J. Stat. Phys. 135 (2009) 201–216. Theorem 2.1 and Section 4.
- [CSZ] H. Cong, Y. Shi, Z. Zhang, *Long-time Anderson localization for the nonlinear Schrödinger equation revisited*, arXiv:2006.04332v2 (19 November 2020); J. Stat. Phys. 182 (2021) 10. Theorem 1.2.
- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002.
- [DHP] W. De Roeck, F. Huveneers, O. A. Prośniak, *Long persistence of localization in a disordered anharmonic chain beyond the atomic limit*, arXiv:2308.11243v2 (2 January 2025); Comm. Math. Phys. 406 (2025) 155. Introduction, Theorems 4 and 5, Sections 4, 5 and 6.1.
- [FKS1] S. Fishman, Y. Krivolapov, A. Soffer, *On the distribution of linear combinations of eigenvalues of the Anderson model*, arXiv:0809.0121v1 (31 August 2008). (10), Corollary 3, Theorem 7.
- [G] *The maximum does not decay like a power of time for the random discrete nonlinear Schrödinger equation: every dimension in the localized regime, and a better exponent in dimension one*, 30 December 2026 (companion note, file RESULT-GENERAL.md).
- [Huv] F. Huveneers, *Drastic fall-off of the thermal conductivity for disordered lattices in the limit of weak anharmonic interactions*, arXiv:1203.3587v5 (16 April 2014); Nonlinearity 26 (2013) 837–854. Sections 4.1 and 5.1.
- [Kl] F. Klopp, *Decorrelation estimates for the eigenlevels of the discrete Anderson model in the localized regime*, arXiv:1004.1261v2 (5 September 2010); Comm. Math. Phys. 303 (2011) 233–260. Lemma 2.4 and its proof.
- [LPPS] J. Li, M.-Q. Pham, T. Pham, C.-Y. Shen, *Explicit dimension expansion for analytic maps and spectral averaging for Jacobi operators with singular site laws*, arXiv:2611.41745v1 (30 November 2026). Theorem 1.10.
- [LW] W. Liu, W.-M. Wang, *Nonlinear Anderson localized states at arbitrary disorder*, arXiv:2201.00173v1 (1 January 2022); Comm. Math. Phys. 405 (2024) 272. Theorems 2.1 and 2.5.
- [M] *The random discrete nonlinear Schrödinger equation with small nonlinearity: moments grow at most with a very small speed, for all times*, 30 December 2026 (companion note, file RESULT-SECOND-MOMENT.md).
- [MSWZ] L. Mi, Y. Sun, P. Wang, J. Zhao, *Super power-law long time dynamical localization for nonlinear disordered Schrödinger equation*, arXiv:2612.26818v1 (16 December 2026), Section 1, Theorem 1.1.
- [V1] *Problem 189 (Bourgain 2004, after (3.15)): the maximum decays more slowly than every power of \(t\), with linear hopping, in dimension one*, 30 December 2026 (companion note, file RESULT.md, here called "version 1").
