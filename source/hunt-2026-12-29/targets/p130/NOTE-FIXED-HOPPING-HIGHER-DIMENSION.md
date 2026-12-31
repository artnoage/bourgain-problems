*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It is a supplement to `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md` in this folder: it proves the hypothesis (H) of that note for hopping between nearest neighbours, \(W>32d^2\) and every dimension \(d\). The result depends on that note and on two papers of this collection, which were also written by AI agents and are not refereed; Section 4 says which statements are used and which checks they have had. Two other AI agents, who had no part in writing the text, audited it (`AUDIT-FIXED-HOPPING-HIGHER-DIMENSION-A.md`: Sections 1.3, 2 and 4, that is, the proof of (H) and the quoted theorems; `AUDIT-FIXED-HOPPING-HIGHER-DIMENSION-B.md`: the rest of Section 1 and Section 3, that is, the passage from (H) to the theorems, together with Sections 1 and 4 to 10 of the first note for \(d\ge2\)). They found no gap, and no error in a theorem, a proof, an exponent or a constant. The reports also contain second derivations of critical steps: the labels and the transfer to the large box in Section 2.3 (A, Section 7), and, for the first note in every dimension, the estimate of \(P^>\) in Lemma 11(b), and Lemma 10(3) (B, Section 5). The corrections of the auditors are made in this version. They concern credits, explanations and wording, among them the reason that is given in Remark 3 of Section 2.4; no theorem and no step of a proof has changed. After the audit the author also corrected the wording of two remarks on `RESULT-GENERAL.md` in Sections 4.3 and 4.4. The paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.pdf` of 31 December 2026 contains the theorems of this note and of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md` with complete proofs in one text; three further AI agents audited it (`AUDIT-PAPER-ALL-TIMES-1.md` to `-3.md` in the folder `targets/p189`). It is not refereed, and no human has checked it. sha256 of the version that was audited: 9b779cc2204b88b9701ba884b0cdfee60a231dc5ec78869297f1535d32ff6557.*

# The discrete nonlinear Schrödinger equation with a random potential and hopping of fixed size in every dimension: almost periodic solutions and no spreading for typical small data at large disorder

**Texts that are used.**

* [G] is `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md` in this folder. Its Theorem 2 is the main ingredient.
* [Tor] is "Almost-periodic solutions with a full set of frequencies for the nonlinear random Schrödinger equation on the lattice", 22 December 2026, `papers/p218-full-dimensional-tori-random-nls.pdf`. We use Proposition 1(a).
* [Eig] is "Non-resonance of the eigenvalues of the Anderson model, and long-time localization for the non-linear random Schrödinger equation at fixed hopping", 22 December 2026, `papers/p218-eigenvalues-anderson-model-nonresonance.pdf`. We use Theorem 3(iv) and Lemma 13.
* [A], [B] and [D] are, as in [G], the notes `RESULT.md`, `NOTE-NLS-RANDOM-POTENTIAL.md` and `NOTE-GIVEN-DATUM.md` in this folder. They are used only through [G]: two lemmas of [A], and Theorem 3 of [D], whose proof uses Sections 4.1 to 4.4 of [B].

Formulas with a number like (1.9), and the sections, lemmas and propositions named in Section 3, belong to [G]. The formulas of this note have simple numbers. The name "Proposition 3" continues the numbering of the propositions in [G].

## 0. Summary

On \(\mathbb Z^d\) we study the equation

\[ \mathrm i\dot q_x=V_xq_x+\sum_{|y-x|_1=1}q_y+b_x|q_x|^2q_x\qquad(x\in\mathbb Z^d), \tag{1}\]

where the \(V_x\) are independent and uniformly distributed on \([0,W]\), and the \(b_x\) are fixed numbers of one sign with \(1\le|b_x|\le b_*\).

[G] proves the following, under a hypothesis (H) on the linear operator in finite boxes. Typical small data with a given profile, which decreases like a large power of \(|x|\) or exponentially with a small rate, lie on invariant tori of full dimension. The solutions are almost periodic in time, and they keep the profile for all times, up to small losses. So they do not spread. In [G] the hypothesis (H) is verified for \(d=1\) and every \(W>0\).

Here (H) is verified for every \(d\ge1\), if \(W>32d^2\) (Proposition 3). So for these \(W\) the theorem of [G] is true in every dimension without a hypothesis. This is the Theorem in Section 1.2.

(H) asks for three things: all eigenvectors of the matrices are localised and can be labelled by the sites of the box, they are not spread out too much, and the numbers \(\lambda_a-\lambda_b\) and \(\lambda_a+\lambda_b-\lambda_c-\lambda_d\) have polynomial lower bounds with large probability. The localisation at large disorder is well known (Aizenman and Molchanov). The labels are found with Hall's marriage theorem. For the third part we use a theorem of [Eig] on linear combinations of the eigenvalues in finite sets, in every dimension. It is applied in boxes of logarithmic size, and the result is transferred to the large box as in [G].

The new part of this note is only the verification of (H). Section 3 goes through the proof of Theorem 2 in [G] once more and lists the places where the dimension matters. The Theorem depends on Theorem 2 of [G] (which uses two lemmas of [A] and Theorem 3 of [D], and through the latter Sections 4.1 to 4.4 of [B]), on Proposition 1(a) of [Tor], and on Theorem 3(iv) and Lemma 13 of [Eig].

## 1. Results

### 1.1 The equation and the data

Let \(J=\mathbb Z^d\), \(d\ge1\), \(|x|=\max_i|x_i|\), \(|x|_1=\sum_i|x_i|\) and \(w_x=\max(1,|x|)\). We consider (1). The potential \(V=(V_x)\) consists of independent random variables which are uniformly distributed on \([0,W]\). The \(b_x\) are fixed real numbers with

\[ 1\le b_x\le b_*\ \text{ for all }x\in J,\qquad\text{or}\qquad-b_*\le b_x\le-1\ \text{ for all }x\in J. \tag{2}\]

This is the equation (1.1) of [G] with the hopping matrix \(T_{xy}=1\) for \(|x-y|_1=1\), \(T_{xy}=0\) otherwise. \(T\) is real, symmetric and of finite range, and \(\|T\|\le2d\). \(H_V=V+T\) is the linear operator in \(\ell^2(J)\).

*Profiles.* Let \(M_0,C_{\mathfrak a}\ge1\) and \(0<\rho_0\le1\). A function \(\mathfrak a:J\to(0,1]\) is a profile with the constants \(M_0,\rho_0,C_{\mathfrak a}\) if

\[ \mathfrak a_x\le C_{\mathfrak a}\,w_x^{-M_0},\qquad\mathfrak a_x\le C_{\mathfrak a}\,e^{\rho_0|x-y|}\,\mathfrak a_y\qquad(x,y\in J). \tag{3}\]

So it decreases at least like a certain power of \(|x|\), and at most exponentially with the rate \(\rho_0\). Examples are \(w_x^{-M}\) with \(M\ge M_0\), \(e^{-\rho|x|}\) with \(0<\rho\le\rho_0\), and \(e^{-|x|^\varsigma}\) with \(0<\varsigma<1\), each with a suitable \(C_{\mathfrak a}\). So in these examples \(C_{\mathfrak a}\), and with it \(C_1,c_1,A_0\) in the Theorem below, depend on \(M\), \(\rho\) or \(\varsigma\).

*Data.* For \(0<A\le1\) let \(a_x=A\mathfrak a_x\). The initial data are

\[ q_x(0)=a_x^{1/2}z_x\qquad(x\in J), \tag{4}\]

where the \(z_x\) are independent of each other and of \(V\), and uniformly distributed (with respect to the area) on \(\{z\in\mathbb C:\alpha_0\le|z|^2\le1\}\), with a fixed number \(\alpha_0\in[0,\frac12]\). For \(\alpha_0=0\) this is the unit disc. \(\mathbb P\) is the probability for the pair \((V,z)\). If \(M_0>d\), the data belong to \(\ell^2(J)\), and there is exactly one solution \(q:\mathbb R\to\ell^2(J)\) ([G], Section 1.1).

\(\mathbb T=\mathbb R/2\pi\mathbb Z\), and \(\mathbb T^J\) has the product topology. For \(l\in\mathbb Z^J\) with finite support \(\operatorname{supp}l=\{j:l_j\ne0\}\) let \(|l|=\sum_j|l_j|\). Diameters are taken with respect to \(|\cdot|\).

### 1.2 The theorem

**Theorem.** *Let \(d\ge1\), \(W>32d^2\) and*

\[ \gamma_0=\min\Bigl(1,\ \tfrac14\log\frac W{32d^2}\Bigr). \]

*There are a number \(M_0\), which depends only on \(d\), and a number \(\rho_0\in(0,1]\), which depends only on \(d\) and \(W\), such that the following is true. Let \(b_*,C_{\mathfrak a}\ge1\). There are \(C_1\ge1\) and \(c_1,A_0\in(0,1)\), which depend only on \(d,W,b_*,C_{\mathfrak a}\), such that for all \(b\) with (2), all profiles \(\mathfrak a\) with the constants \(M_0,\rho_0,C_{\mathfrak a}\), all \(\alpha_0\in[0,\frac12]\) and all \(0<A\le A_0\) the assertions (a)–(d) hold for all \((V,z)\) outside of a set of probability at most \(C_1A^{c_1}\).*

*(a) (No spreading.) The solution \(q\) of (1), (4) is an almost periodic function of \(t\) with values in \(\ell^2(\mathbb Z^d)\). With \(R_x=\frac8{\gamma_0}\log\frac1{a_x}\) we have for all \(x\in\mathbb Z^d\) and all \(t\in\mathbb R\)*

\[ |q_x(t)|^2\le(3R_x)^{2d}\max_{|y-x|\le R_x}a_y\le a_x^{99/100},\qquad\sum_{|y-x|\le R_x}|q_y(t)|^2\ge\tfrac12|q_x(0)|^2 . \tag{5}\]

*(b) (Torus of full dimension.) There are \(\omega\in\mathbb R^J\) with \(l\cdot\omega\ne0\) for all \(l\in\mathbb Z^J\setminus\{0\}\) with finite support, a point \(\mathsf x\in\mathbb T^J\) and a continuous injective map \(\mathcal K:\mathbb T^J\to\ell^2(\mathbb Z^d)\), such that \(t\mapsto\mathcal K(\theta+t\omega)\) is a solution of (1) for every \(\theta\in\mathbb T^J\), and \(q(t)=\mathcal K(\mathsf x+t\omega)\). The orbit of \(q\) is dense in the compact set \(\mathcal K(\mathbb T^J)\). The estimates (5) hold for all points \(\mathcal K(\theta)\) in place of \(q(t)\).*

*(c) (Actions.) \(H_V\) has an orthonormal basis of real eigenfunctions \(\psi_j\), \(j\in\mathbb Z^d\), in \(\ell^2(\mathbb Z^d)\), with \(|\psi_j(x)|\le a_j^{-1/100}e^{-\gamma_0|x-j|}\), and for all \(j\in\mathbb Z^d\) and all \(\theta\in\mathbb T^J\)*

\[ \Bigl||\langle\psi_j,\mathcal K(\theta)\rangle|^2-|\langle\psi_j,q(0)\rangle|^2\Bigr|\le a_j^{1/5}\,|\langle\psi_j,q(0)\rangle|^2,\qquad|\langle\psi_j,q(0)\rangle|^2\ge\tfrac14a_j^{33/32}. \tag{6}\]

*(d) (Frequencies.) Let \(E_j\) be the eigenvalue of \(\psi_j\), and \(B_{ij}=(2-\delta_{ij})\sum_xb_x\psi_i(x)^2\psi_j(x)^2\). Then*

\[ \Bigl|\omega_j-E_j-\sum_iB_{ij}|\langle\psi_i,q(0)\rangle|^2\Bigr|\le a_j^{9/8}\qquad(j\in\mathbb Z^d). \tag{7}\]

These are the assertions (a)–(d) of Theorem 1 of [G], with \(\mathbb Z^d\) in place of \(\mathbb Z\) and \((3R_x)^{2d}\) in place of \((3R_x)^2\). For \(d=1\) the theorem says nothing new, up to the values of the constants: Theorem 1 of [G] is true for every \(W>0\). For \(d=2\) the condition is \(W>128\), for \(d=3\) it is \(W>288\).

*Proof.* By Proposition 3 in Section 2 the hypothesis (H) of [G] is true, with a number \(K_0\) which depends only on \(d\), with the number \(\gamma_0\) above, and with constants \(C_H,c_H,N_0\) which depend only on \(d\) and \(W\). So the theorem is Theorem 2 of [G]. See Section 3 for the proof of Theorem 2 in dimension \(d\ge2\). ∎

**Corollary.** *Let \(W>32d^2\), and let \(b\), \(\mathfrak a\) and \(\alpha_0\) as in the Theorem be fixed. For almost every potential \(V\) there is \(n_0(V)\) such that for \(A=2^{-n}\), \(n\ge n_0(V)\), the assertions (a)–(d) are true for all \(z\) outside of a set of probability at most \(A^{c_1/3}\). For almost every pair \((V,z)\) there is \(n_0(V,z)\) such that (a)–(d) are true for \(A=2^{-n}\) with every \(n\ge n_0(V,z)\).*

*Proof.* As in [G], Section 1.2. By the theorem of Fubini and Chebyshev's inequality the probability of the \(V\) for which the exceptional set of the \(z\) has a probability larger than \(A^{c_1/3}\) is at most \(C_1A^{2c_1/3}\). The sum over \(A=2^{-n}\) is finite, and the first assertion follows from the lemma of Borel and Cantelli. The second one follows in the same way from \(\sum_nC_12^{-nc_1}<\infty\). ∎

### 1.3 Other normalisations

Often \(V_x\) is uniformly distributed on \([0,1]\), the hopping is \(\varepsilon\), and the nonlinear term has a coefficient \(\delta\):

\[ \mathrm i\dot u_x=V_xu_x+\varepsilon\sum_{|y-x|_1=1}u_y+\delta|u_x|^2u_x,\qquad0<32d^2|\varepsilon|<1,\quad\delta\ne0. \tag{8}\]

If \(\varepsilon>0\), then \(u_x(t)=(\varepsilon/|\delta|)^{1/2}q_x(\varepsilon t)\) transforms (8) into (1) with the potential \(V/\varepsilon\), which is uniformly distributed on \([0,W]\) with \(W=1/\varepsilon>32d^2\), and with \(b_x=\operatorname{sgn}\delta\). If \(\varepsilon<0\), we first replace \(u_x\) by \((-1)^{x_1+\dots+x_d}u_x\). This changes the sign of \(\varepsilon\) and nothing else, also not the law of the data. For data \(u_x(0)=(A'\mathfrak a_x)^{1/2}z_x\) we get the number \(A=A'|\delta|/|\varepsilon|\) in the Theorem. So the condition of smallness is \(A'|\delta|\le|\varepsilon|A_0\). For a fixed \(\varepsilon\) it holds if the data are small, and also for data of a fixed size if \(\delta\) is small. \(M_0\) depends only on \(d\), and \(\rho_0\) only on \(d\) and \(\varepsilon\). The other constants depend also on \(\varepsilon\), and nothing is claimed about uniformity for \(\varepsilon\to0\).

If \(V_x\) is uniformly distributed on another interval, of length \(W'\), the condition is \(32d^2|\varepsilon|<W'\), because a constant can be removed from the potential by the transformation \(u\to e^{\mathrm i\tau t}u\).

### 1.4 Examples

*A large power.* Let \(\mathfrak a_x=w_x^{-M}\), \(M\ge M_0\). For \(|y-x|\le R_x\) we have \(w_x\le w_y(1+R_x)\). So (5) gives, for small \(A\) and all \((V,z)\) outside of the exceptional set of the Theorem,

\[ |q_x(t)|^2\le\Bigl(\frac{24}{\gamma_0}\log\frac1{a_x}\Bigr)^{M+2d}a_x\qquad(x\in\mathbb Z^d,\ t\in\mathbb R). \]

Hence \(\sum_xw_x^{2\mathsf s}|q_x(t)|^2\) is bounded in \(t\) for every \(\mathsf s<\frac{M-d}2\). In particular the second moment \(\sum_x|x|^2|q_x(t)|^2\) is bounded in \(t\), since \(M\ge M_0\ge200d\) (see below).

*A slow exponential.* Let \(\mathfrak a_x=e^{-\rho|x|}\), \(0<\rho\le\rho_0\). Then, for \(A\le A_0\) and all \((V,z)\) outside of the exceptional set of the Theorem, \(|q_x(t)|^2\le(A\,e^{-\rho|x|})^{99/100}\) for all \(x\) and \(t\).

*Every profile.* For \(A\le A_0\), all \((V,z)\) outside of the exceptional set of the Theorem and every \(R\ge1\)

\[ \sup_{t\in\mathbb R}\sum_{|x|>R}|q_x(t)|^2\le\sum_{|x|>R}a_x^{99/100}. \tag{9}\]

The right side does not depend on \(V\) and \(z\), and it tends to \(0\) for \(R\to\infty\).

*The numbers \(M_0\) and \(\rho_0\).* As in [G] we make no attempt to find good values. By [G], Section 4.1, \(M_0=\max(4K_0/\beta,200d)\) with a number \(\beta\le\frac1{100}\) which depends only on \(d\). With \(K_0=56d+41\) from Proposition 3 this is at least \(400(56d+41)\), and it is in fact much larger. \(\rho_0\) is smaller than \(10^{-5}\gamma_0\). \(A_0\) and \(c_1\) are extremely small as well.

### 1.5 What this means for the two questions

*Problem P130 (tori with realistic decay).* Bourgain's survey of 2004 (Russian Math. Surveys 59:2, 231–246), p. 243, considers systems on \(\mathbb Z\) with the Hamiltonian

\[ \sum_{j\in\mathbb Z}V_j|q_j|^2+\varepsilon\sum_j(\bar q_jq_{j+1}+q_j\bar q_{j+1})+\delta\sum_j\prod_{k\in S_j}q_k^{n_k}\bar q_k^{n_k'} \]

((3.24) there), with independent, identically distributed \(V_j\). For invariant tori of full dimension he writes about conditions on the decay of the actions, in the case \(\varepsilon=0\): "(the problem is apparently open under the assumption of polynomial decay)". [G] treats the on-site term \(|q_j|^4\) with a uniformly distributed potential, for every \(\varepsilon\ne0\) on \(\mathbb Z\). The profile may decrease like \(|x|^{-M}\), but only with \(M\ge M_0\), a very large number (Section 1.4). The Theorem gives the same on \(\mathbb Z^d\), \(d\ge2\), for \(32d^2|\varepsilon|<1\). As the systems (3.24) live on \(\mathbb Z\), this is an extension of the question and not a part of it. For \(d=1\) the present note adds only a smaller number \(K_0\) (Remark 2 in Section 2.4). Interactions between different sites are not covered.

*Problem P189 (localisation and diffusion for the random equation).* In the same survey, pp. 241–242, Bourgain writes about the equation \(\mathrm i\,\partial u/\partial t=(\varepsilon\Delta+V)u+\delta|u|^{2p}u\) on \(\mathbb Z^D\) with random \(V\), (3.15) there: "If \(\delta\) [\(\ne\)] 0 in (3.15), then natural questions concern 'non-linear localization', diffusion rate, and so on. These problems seem to be largely unresolved." J. Bourgain and W.-M. Wang (JEMS 10 (2008), 1–45, arXiv:0805.4632, (1.4)) ask whether for \(u(0)\in\ell^2(\mathbb Z^d)\) and every \(\kappa>0\) there is \(R\) such that the \(\ell^2\)-norm of \(u(t)\) outside of \([-R,R]^d\) is smaller than \(\kappa\) for all \(t\). For \(p=1\), \(D\ge2\), a uniformly distributed potential and large disorder, (9) says that the answer is yes for typical small data of the class in Section 1.1 (in the normalisation (8): \(A'|\delta|\le|\varepsilon|A_0\), where \(A_0\) depends on \(\varepsilon\)), and the second moment of these solutions is bounded for all times. For \(D=1\) this is contained in [G], for every \(\varepsilon\ne0\). Here "typical" means: outside of a set of small probability for the pair of the potential and the data. The Theorem is a statement about this class of data only. For general data in \(\ell^2(\mathbb Z^D)\) the question stays open, also at large disorder.

### 1.6 What is not settled

1. *Data with finite support, or with a faster decay than \(e^{-\rho_0|x|}\).* They are not covered, for the reason given in [G], Section 11, item 1: the parameters of the proof are the actions of the eigenfunctions, and far away these actions would be dominated by the tails of the other eigenfunctions. This is not a question of constants. A new idea is needed.

2. *Exceptional sets.* For every \(A\) there is an exceptional set of pairs \((V,z)\), about which nothing is said. It depends also on \(b\), \(\mathfrak a\) and \(\alpha_0\). It is not known whether almost every pair is good for all small \(A\) ([G], Section 11, item 2). No stability of the tori is claimed.

3. *Small disorder.* The condition \(W>32d^2\) is used only for the localisation of all eigenvectors (Input 1 in Section 2.1). The number \(32\) is not optimal. If the estimate of Input 1 is known for other \(W\), the Theorem is true for them, too (Remark 1 in Section 2.4). For \(d\ge2\) and general \(W\) it is not known. It concerns all eigenfunctions, also those in the middle of the spectrum. For \(d=2\) one expects that it is true for every \(W>0\), and for \(d\ge3\) and small \(W\) that it is false. So for small \(W\) this is not a small change.

4. *Other hopping of finite range.* Theorem 2 of [G] allows every real symmetric matrix \(T\) of finite range. For Input 1 the method of Aizenman and Molchanov should give the same with other constants. The proof of Input 2 in [Eig] is written for nearest neighbours: it computes an eigenfunction layer by layer in one direction. We have not checked an extension, and it is not clear that it needs only small changes. So nothing is claimed for other hopping. Hopping of infinite range is excluded already by the assumptions of Theorem 2 of [G].

5. *Other distributions of \(V_x\).* Both inputs are proved in [Tor] and [Eig] for independent \(V_x\) with uniformly bounded densities on a bounded interval; the \(V_x\) need not be identically distributed. [G] uses the uniform distribution also in Section 6, where the potential is a parameter. There it seems to be sufficient that the density is bounded from above and below and Lipschitz continuous on an interval ([G], Section 11, item 6), but this has not been checked. For distributions without a bounded density both Input 2 and Section 6 of [G] would need new arguments.

6. *Other nonlinear terms.* The powers \(|u|^{2p}u\) with \(p\ge2\), coefficients \(b_x\) with different signs, and interactions between different sites are not treated.

7. *Slower decay.* The profiles decrease at least like \(w_x^{-M_0}\), and \(M_0\ge400(56d+41)\) is very large. For \(\mathfrak a_x=w_x^{-M}\) with \(d<M<M_0\) nothing is proved.

8. *Given data and other laws of the data.* The statement is about most data for the product measure of Section 1.1, jointly with the potential. For a prescribed sequence (for example \(z_x=1\) for all \(x\)) and typical \(V\), and for other laws of \(z\) (Gaussian, or dependent on \(V\)), nothing is claimed.

9. *The size of the data.* \(A_0\) is not explicit. It depends on \(W\), and nothing uniform is claimed for \(W\to32d^2\) or \(W\to\infty\). In the normalisation (8) this means \(A'|\delta|\le|\varepsilon|A_0\) with \(A_0\) depending on \(\varepsilon\). So the range \(|\varepsilon|\ll A'|\delta|\) is not covered.

## 2. The hypothesis (H) at large disorder

For \(N\in\mathbb N\) let \(\Lambda_N=\{x\in\mathbb Z^d:|x|\le N\}\). For a finite set \(\Lambda\subset\mathbb Z^d\) let \(H_\Lambda=(V_x\delta_{xy}+T_{xy})_{x,y\in\Lambda}\), and \(H_{V,N}=H_{\Lambda_N}\). We repeat the hypothesis of [G], Section 1.3.

**(H)** *There are \(K_0,C_H,N_0\ge1\) and \(\gamma_0,c_H\in(0,1]\) such that for all \(N\ge N_0\) and all \(t\ge1\) the following is true with probability at least \(1-C_Ht^{-c_H}\). \(H_{V,N}\) has an orthonormal basis of real eigenvectors \(\varphi_j\), \(j\in\Lambda_N\), with eigenvalues \(\lambda_j\), such that for all \(j,x\in\Lambda_N\), and for all \(l\in\mathbb Z^{\Lambda_N}\) with \(|l|\in\{2,4\}\), \(\sum_il_i=0\), \(l_j\ne0\)*

\[ |\varphi_j(x)|\le(t\,w_j)^{K_0}e^{-\gamma_0|x-j|},\qquad\sum_{y\in\Lambda_N}\varphi_j(y)^4\ge(t\,w_j)^{-K_0},\qquad|l\cdot\lambda|\ge\bigl(t\,w_j\,(1+\operatorname{diam}\operatorname{supp}l)\bigr)^{-K_0}. \tag{10}\]

### 2.1 Two inputs

Let \(W>32d^2\) and

\[ \mu=\tfrac12\log\frac W{32d^2}>0 . \]

**Input 1 (localisation).** *For all \(N\in\mathbb N\) and all \(x,y\in\Lambda_N\)*

\[ \mathbb E\sum_n|\varphi_n(x)||\varphi_n(y)|\le3\,e^{-\mu|x-y|}, \tag{11}\]

*where \((\varphi_n)\) is an orthonormal basis of real eigenvectors of \(H_{V,N}\).*

**Input 2 (combinations of eigenvalues).** *Almost surely all eigenvalues of \(H_\Lambda\) are simple, for every finite \(\Lambda\subset\mathbb Z^d\). There are \(L_0\in\mathbb N\), which depends only on \(d\), and a constant \(C\), which depends only on \(d\) and \(W\), with the following property. Let \(\Lambda\subset\mathbb Z^d\) be a finite set such that every point of \(\Lambda\) lies in a cube of side \(L_0\) (a translate of \(\{1,\dots,L_0\}^d\)) which is contained in \(\Lambda\). Then for \(m\in\{2,3,4\}\), \(c\in\mathbb Z^m\setminus\{0\}\) and \(\eta>0\)*

\[ \mathbb P\bigl(|c_1E_1+\dots+c_mE_m|\le\eta\text{ for some distinct eigenvalues }E_1,\dots,E_m\text{ of }H_\Lambda\bigr)\le C\,\bigl(|\Lambda|^{14}\eta\bigr)^{1/5}. \tag{12}\]

Sets \(\Lambda\) as in Input 2 are called *regular*. Section 4 contains the theorems from which the two inputs are taken, with their hypotheses, and the computation of the constants.

### 2.2 The proposition

**Proposition 3.** *Let \(d\ge1\), \(T_{xy}=1\) for \(|x-y|_1=1\), \(T_{xy}=0\) otherwise, and \(W>32d^2\). Then (H) is true with*

\[ K_0=56d+41,\qquad\gamma_0=\min\bigl(1,\tfrac\mu2\bigr),\qquad c_H=1,\qquad N_0=L_0, \]

*and with a number \(C_H\) which depends only on \(d\) and \(W\).*

### 2.3 Proof

\(C\ge1\) denotes constants which depend only on \(d\) and \(W\) and may change from line to line. The numbers \(2\le t_0\le t_1\) are sufficiently large and depend only on \(d\) and \(W\). The numbers \(K_1\), \(\varsigma\), \(K\) below are explicit functions of \(d\) and \(W\); they are fixed before \(t_0\) and \(t_1\). For \(t<t_1\) there is nothing to prove, if \(C_H\ge t_1\). Let \(N\ge L_0\) and \(\Lambda=\Lambda_N\). We may assume that the eigenvalues of \(H_\Lambda\) are simple. Let \(\varphi_n\), \(n=1,\dots,|\Lambda|\), be its normalised real eigenvectors, which are unique up to their signs. We often use

\[ w_x\le w_y(1+|x-y|). \tag{13}\]

*Step 1. Localisation around a maximum point.* Let \(\mathcal L_t\) be the event that for all \(x,y\in\Lambda\)

\[ \sum_n|\varphi_n(x)||\varphi_n(y)|\le t\,w_y^{d+1}(1+|x-y|)^{d+1}e^{-\mu|x-y|}. \tag{14}\]

By (11) and Chebyshev's inequality the probability of the complement is at most

\[ \sum_{x,y\in\mathbb Z^d}3\,t^{-1}w_y^{-d-1}(1+|x-y|)^{-d-1}\le\frac Ct . \]

Assume (14). For an eigenvector \(\varphi=\varphi_n\) let \(\bar x=\bar x_n\) be the first point, in a fixed order of \(\Lambda\), at which \(|\varphi|\) is maximal, and \(\mathsf m=\varphi(\bar x)^2\). By (14) with \(y=\bar x\)

\[ \varphi(x)^2\le|\varphi(x)||\varphi(\bar x)|\le t\,w_{\bar x}^{d+1}(1+|x-\bar x|)^{d+1}e^{-\mu|x-\bar x|}\qquad(x\in\Lambda). \tag{15}\]

So \(\sum_{|x-\bar x|>\mathsf r}\varphi(x)^2\le C\,t\,w_{\bar x}^{d+1}e^{-\mu\mathsf r/2}\le\frac12\) for \(\mathsf r=C\log(t\,w_{\bar x})\) with a suitable \(C\). Hence \((2\mathsf r+1)^d\,\mathsf m\ge\frac12\), and \(\mathsf m\ge(C\log(t\,w_{\bar x}))^{-d}\). Dividing the second inequality in (15) by \(|\varphi(\bar x)|=\mathsf m^{1/2}\) we obtain for \(t\ge t_0\)

\[ |\varphi(x)|\le(t\,w_{\bar x})^{d+2}\,e^{-\frac\mu2|x-\bar x|}\quad(x\in\Lambda),\qquad\sum_{y\in\Lambda}\varphi(y)^4\ge\mathsf m^2\ge(t\,w_{\bar x})^{-1}. \tag{16}\]

Since \(\sum_n\varphi_n(x)^2=1\), at most \((C\log(t\,w_x))^d\) eigenvectors have \(\bar x_n=x\), and for \(t\ge t_0\) this number is at most \(t\,w_x\).

*Step 2. Labels.* Let

\[ K_1=\frac{6d+14}\mu,\qquad\rho_j=K_1\log(t\,w_j)\quad(j\in\Lambda). \]

For \(\mathsf A\subset\Lambda\) let \(\mathsf N(\mathsf A)\) be the set of the indices \(n\) such that \(|\bar x_n-j|\le\rho_j\) for at least one \(j\in\mathsf A\). We claim \(|\mathsf A|\le|\mathsf N(\mathsf A)|\) for every \(\mathsf A\). As the matrix \((\varphi_n(j))\) is orthogonal,

\[ |\mathsf A|=\sum_{j\in\mathsf A}\sum_n\varphi_n(j)^2\le|\mathsf N(\mathsf A)|+\sum_{j\in\mathsf A}\ \sum_{n:\,|\bar x_n-j|>\rho_j}\varphi_n(j)^2 , \]

since \(\sum_j\varphi_n(j)^2=1\) for \(n\in\mathsf N(\mathsf A)\), and \(|\bar x_n-j|>\rho_j\) for all \(j\in\mathsf A\) if \(n\notin\mathsf N(\mathsf A)\). By (16), by the bound for the number of the \(n\) with \(\bar x_n=x\), and by (13) the inner sum is at most

\[ \sum_{|x-j|>\rho_j}(t\,w_x)^{1+2(d+2)}e^{-\mu|x-j|}\le(t\,w_j)^{2d+5}\sum_{|x-j|>\rho_j}(1+|x-j|)^{2d+5}e^{-\mu|x-j|}\le C\,(t\,w_j)^{2d+5}e^{-\frac\mu2\rho_j}=C\,(t\,w_j)^{-d-2}, \]

because \(\frac\mu2K_1=3d+7\). The sum over all \(j\in\mathbb Z^d\) is at most \(Ct^{-d-2}<1\) for \(t\ge t_0\). So \(|\mathsf A|<|\mathsf N(\mathsf A)|+1\), and this is the claim.

By Hall's theorem there is an injective map \(j\mapsto n(j)\) from \(\Lambda\) to the set of the indices with \(|\bar x_{n(j)}-j|\le\rho_j\). It is a bijection, since there are \(|\Lambda|\) indices. From now on we write \(\varphi_j\) for \(\varphi_{n(j)}\), \(x_j\) for \(\bar x_{n(j)}\), and \(\lambda_j\) for the eigenvalue. So for \(t\ge t_0\)

\[ |x_j-j|\le K_1\log(t\,w_j),\qquad t\,w_{x_j}\le t\,w_j(1+\rho_j)\le(t\,w_j)^2\qquad(j\in\Lambda), \tag{17}\]

and by (16)

\[ |\varphi_j(x)|\le(t\,w_j)^{2(d+2)}e^{\frac\mu2\rho_j}e^{-\frac\mu2|x-j|}=(t\,w_j)^{5d+11}e^{-\frac\mu2|x-j|},\qquad\sum_y\varphi_j(y)^4\ge(t\,w_j)^{-2}. \tag{18}\]

As \(5d+11\le K_0\) and \(\gamma_0\le\frac\mu2\), these are the first two inequalities in (10).

*Step 3. Combinations of eigenvalues in smaller boxes.* Let \(\varsigma=14d+10\). For \(x\in\Lambda\) and integers \(L_0\le r\le2N\) let \(B(x,r)=\{y\in\Lambda:|y-x|\le r\}\). This is a product of \(d\) intervals, and each of them has at least \(r+1\) and at most \(2r+1\) sites. (If neither \([x_i,x_i+r]\) nor \([x_i-r,x_i]\) is contained in \([-N,N]\), then the \(i\)-th interval is \([-N,N]\), and it has \(2N+1\ge r+1\) sites.) So \(B(x,r)\) is regular. Let \(\mathcal N_t\) be the event that for all these \(x,r\) the eigenvalues \(E_1,E_2,\dots\) of \(H_{B(x,r)}\) are simple, and that

\[ \Bigl|\sum_kl_kE_k\Bigr|\ge\eta(x,r):=(t\,w_x\,r)^{-\varsigma}\qquad\text{for all integer vectors }l\text{ with }|l|\in\{2,4\},\ \sum_kl_k=0. \tag{19}\]

Up to their order and a common sign, the non-zero components of such an \(l\) are \((1,-1)\), \((2,-2)\), \((2,-1,-1)\) or \((1,1,-1,-1)\). So by Input 2, used for these four vectors \(c\),

\[ \mathbb P(\mathcal N_t^c)\le\sum_{x\in\Lambda}\sum_{r=L_0}^{2N}C\,\bigl((2r+1)^{14d}\,\eta(x,r)\bigr)^{1/5}\le C\,t^{-(14d+10)/5}\sum_{x\in\mathbb Z^d}w_x^{-(14d+10)/5}\sum_{r\ge1}r^{-2}\le\frac Ct , \]

since \(\frac15(14d+10)>d\).

*Step 4. The box \(\Lambda_N\).* Let \(t\ge t_1\), and assume that \(\mathcal L_t\) and \(\mathcal N_t\) occur. By Steps 1 and 3 the probability of this is at least \(1-C/t\). We show the third inequality in (10). This is the argument at the end of Section 3.4 of [G], with other numbers.

Let \(l\in\mathbb Z^\Lambda\), \(|l|\in\{2,4\}\), \(\sum_il_i=0\), \(j\in\operatorname{supp}l\), \(R=\operatorname{diam}\operatorname{supp}l\), and

\[ \mathsf Q=t\,w_j(1+R). \]

For \(i\in\operatorname{supp}l\) we have \(t\,w_i\le\mathsf Q\) by (13). So by (17)

\[ |x_i-i|\le K_1\log\mathsf Q,\qquad t\,w_{x_i}\le\mathsf Q^2,\qquad|x_i-x_j|\le R+2K_1\log\mathsf Q\qquad(i\in\operatorname{supp}l). \tag{20}\]

Let

\[ K=\frac8\mu\,(2d+5+4\varsigma),\qquad r=\min\bigl(2N,\ R+\lceil K\log\mathsf Q\rceil+L_0\bigr),\qquad B=B(x_j,r),\qquad\eta=\eta(x_j,r). \]

We have \(\mu K=464d+360\ge4\mu K_1=24d+56\). For \(t\ge t_1\) we have \(r\le\mathsf Q^2\), and with (20)

\[ \eta=(t\,w_{x_j}r)^{-\varsigma}\ge\mathsf Q^{-4\varsigma}. \tag{21}\]

If \(r=2N\), then \(B=\Lambda\), and (19) for this box is stronger than the claim. Let \(r<2N\), so that \(r=R+\lceil K\log\mathsf Q\rceil+L_0\). For \(y\in\Lambda\setminus B\) and \(i\in\operatorname{supp}l\)

\[ |y-x_i|\ge|y-x_j|-|x_i-x_j|\ge r-R-2K_1\log\mathsf Q\ge(K-2K_1)\log\mathsf Q\ge\tfrac12K\log\mathsf Q . \]

Let \(\varphi_i'\) be the restriction of \(\varphi_i\) to \(B\), extended by \(0\). By (16) and (20) \(|\varphi_i(y)|\le\mathsf Q^{2(d+2)}e^{-\frac\mu2|y-x_i|}\). Hence

\[ \|\varphi_i-\varphi_i'\|^2=\sum_{y\in\Lambda\setminus B}\varphi_i(y)^2\le C\,\mathsf Q^{4(d+2)}\,\mathsf Q^{-\frac{\mu K}4},\qquad\|\varphi_i-\varphi_i'\|\le C\,\mathsf Q^{2d+4-\frac{\mu K}8}=C\,\mathsf Q^{-1-4\varsigma}. \]

For \(y\in B\) the equation \(H_\Lambda\varphi_i=\lambda_i\varphi_i\) says \(((H_B-\lambda_i)\varphi_i')(y)=-\sum_{y'\in\Lambda\setminus B}T_{yy'}\varphi_i(y')\). So \(\|(H_B-\lambda_i)\varphi_i'\|\le\|T\|\,\|\varphi_i-\varphi_i'\|\le2d\,\|\varphi_i-\varphi_i'\|\). For \(t\ge t_1\) it follows with (21) that

\[ \|\varphi_i-\varphi_i'\|\le\epsilon,\quad\|(H_B-\lambda_i)\varphi_i'\|\le\epsilon\quad(i\in\operatorname{supp}l),\qquad\epsilon:=\tfrac1{100}\,\mathsf Q^{-4\varsigma}\le\tfrac1{100}\,\eta . \tag{22}\]

*Eigenvalues of \(H_B\) close to the \(\lambda_i\).* Let \(E_k\) be the eigenvalues of \(H_B\), and \(\psi_k\) its normalised real eigenvectors. By (19) with \(|l|=2\)

\[ |E_k-E_{k'}|\ge\eta\qquad(k\ne k'). \tag{23}\]

For \(i\in\operatorname{supp}l\) let \(k(i)\) be an index for which \(|E_k-\lambda_i|\) is minimal. If \(k\ne k(i)\), then \(\eta\le|E_k-\lambda_i|+|E_{k(i)}-\lambda_i|\le2|E_k-\lambda_i|\). By (22)

\[ \sum_k\langle\psi_k,\varphi_i'\rangle^2(E_k-\lambda_i)^2=\|(H_B-\lambda_i)\varphi_i'\|^2\le\epsilon^2,\qquad\text{so}\quad\sum_{k\ne k(i)}\langle\psi_k,\varphi_i'\rangle^2\le\frac{4\epsilon^2}{\eta^2}\le\frac1{100}. \tag{24}\]

As \(\|\varphi_i'\|^2=1-\|\varphi_i-\varphi_i'\|^2\ge1-\epsilon^2\), we get \(\langle\psi_{k(i)},\varphi_i'\rangle^2\ge\frac9{10}\), and then the first sum in (24) gives

\[ |E_{k(i)}-\lambda_i|\le2\epsilon\qquad(i\in\operatorname{supp}l). \tag{25}\]

*The numbers \(k(i)\) are different.* Suppose \(k(i)=k(i')=k\) with \(i\ne i'\). In \(\langle\varphi_i',\varphi_{i'}'\rangle=\sum_n\langle\psi_n,\varphi_i'\rangle\langle\psi_n,\varphi_{i'}'\rangle\) the term \(n=k\) has a modulus of at least \(\frac9{10}\), and the sum of the other terms has a modulus of at most \(\frac1{100}\), by (24) and the inequality of Cauchy and Schwarz. So \(|\langle\varphi_i',\varphi_{i'}'\rangle|\ge\frac9{10}-\frac1{100}\). On the other hand \(\langle\varphi_i,\varphi_{i'}\rangle=0\), and \(\varphi_i'\), \(\varphi_{i'}'\) vanish outside of \(B\), while \(\varphi_i-\varphi_i'\), \(\varphi_{i'}-\varphi_{i'}'\) vanish on \(B\). So \(\langle\varphi_i',\varphi_{i'}'\rangle=-\langle\varphi_i-\varphi_i',\varphi_{i'}-\varphi_{i'}'\rangle\), and the modulus is at most \(\epsilon^2\). This is a contradiction.

*End of the proof.* So \(\sum_il_iE_{k(i)}\) is a combination of distinct eigenvalues of \(H_B\) with the same coefficients as in \(l\cdot\lambda\). By (19) its modulus is at least \(\eta\). With (25), \(\sum_i|l_i|\le4\), (22) and (21)

\[ |l\cdot\lambda|\ge\eta-8\epsilon\ge\tfrac12\,\eta\ge\tfrac12\,\mathsf Q^{-4\varsigma}\ge\mathsf Q^{-4\varsigma-1}=\bigl(t\,w_j(1+R)\bigr)^{-(56d+41)} . \]

This is the third inequality in (10). So for \(t\ge t_1\) all inequalities in (10) hold with probability at least \(1-C/t\). ∎

### 2.4 Remarks

1. *Where the condition \(W>32d^2\) is used.* Only in Input 1. Input 2 is true for every \(W>0\), with a constant \(C\) which depends on \(W\). Suppose that for some \(W>0\) the estimate (11) holds for all \(N\) with other constants \(C_{\rm loc}\) and \(\mu_*>0\) in place of \(3\) and \(\mu\). Then the proof gives (H) with the same \(K_0\), \(c_H\) and \(N_0\), with \(\gamma_0=\min(1,\frac12\mu_*)\), and with a number \(C_H\) which depends also on \(C_{\rm loc}\) and \(\mu_*\).

2. *Dimension one.* For \(d=1\) and every \(W>0\) Lemma 1 of [G] is such an estimate, with a number \(\mu_*=\gamma\in(0,1]\). So for \(d=1\) (H) is true with \(K_0=97\) and with the same \(\gamma_0=\frac\gamma2\) as in [G], where \(K_0=8\cdot576=4608\). This only makes the number \(M_0\) in Theorem 1 of [G] smaller. The proof in [G] does not need [Eig].

3. *The example of the unit square.* [G], Section 11, item 5, describes a difficulty in dimension \(d\ge2\). Let four sites form a unit square, with the values \(V_1,\dots,V_4\) of the potential in cyclic order. For the matrix of these four sites alone the combination \(f=\lambda_a+\lambda_b-\lambda_c-\lambda_d\) and its gradient vanish if \(V_1=V_3\) and \(V_2=V_4\); for \(V=(p+a,p'+b,p-a,p'-b)\) one has \(f=\frac12(p-p')(a^2-b^2)+\dots\), a saddle in \((a,b)\). In a larger box at large disorder the gradient is small, according to second-order perturbation theory, near a set which is given by two conditions \(V_1-V_3=\delta\), \(V_2-V_4=\delta'\), where \(\delta,\delta'\) are typically of the size \(1/W\) and depend on the potential at the neighbours of the square. So a proof with many independent groups of sites seems to be impossible. This is no contradiction to Input 2: (12) bounds the probability that the combination is small, and not its gradient. In the proof in [Eig] the gradient is considered on cubes of a fixed side \(L_0\), and it is bounded from below only by a very small number: outside of a set of probability \(Cu\) by a power of \(u/|\Lambda|\), with a constant which depends on \(W\). Small values of the gradient near the set above are not excluded by this bound, and they need not be excluded. For (H) it is sufficient that the right side of (12) contains some positive power of \(\eta\); the value of the exponent influences only \(K_0\).

## 3. From (H) to the Theorem: the places where the dimension matters

Theorem 2 of [G] is formulated for every \(d\ge1\), and Sections 4–10 of [G], which contain its proof, are written for \(J=\mathbb Z^d\). Sections 2 and 3 of [G] use \(d=1\) (transfer matrices, intervals, the order of \(\mathbb Z\)). No lemma, proposition or formula of these two sections is used in Sections 4–10. We have read Sections 4–10 once more for \(d\ge2\), line by line. The result is that nothing there uses \(d=1\). In short:

* The *dimension* enters only through the number of the sites in a ball, which is at most \((2r+1)^d\), through the convergence of sums over \(\mathbb Z^d\), and through the numbers \(200d\), \(24+2d\) and \(23+2d\) in the definitions of \(M_0\), \(C_0\), \(K_1\) and \(K_2\), which are chosen for these two purposes.
* The *hopping* enters only through three properties: \(T\) is real and symmetric, it defines a bounded operator, and it has finite range.
* The *matrices \(H_{V,N}\)* enter only through (H). It is used once, in Section 4.2, to obtain the inequalities (4.6) for most potentials. After that only (4.6) is used.

The following list contains the main places at which one of these three things is used. Its last item names a few more places, which are harmless.

* **Section 1.1** (existence and uniqueness of the solution). The data belong to \(\ell^2(\mathbb Z^d)\), because \(M_0\ge200d>d\). \(H_V\) is bounded, and the cubic term is locally Lipschitz continuous in \(\ell^2(\mathbb Z^d)\).

* **Section 4.1** (numbers). There are at most \(Cn^{d-1}\) sites with \(|j|=n\). So \(\sum_ja_j^x\le CA^x\) if \(M_0x>d\), and for \(x\ge\frac1{128}\) we have \(M_0x\ge\frac{200}{128}d>d\). The smallest exponent which occurs in the later sections is \(\frac\kappa2=\frac1{64}\) (Section 6.5). The sums in (4.4) converge on \(\mathbb Z^d\), with constants which depend on \(d\) and \(\gamma_0\), since \(|p|\rho_0\le10^{-3}\gamma_0\). The number \(C_0=\frac{40}{\gamma_0}(3n_*+24+2d)\) contains the dimension. \(\rho_0=\beta/(\ell_*C_0)\le10^{-5}\gamma_0\) holds, because \(\beta\le\frac1{100}\), \(\ell_*\ge1\) and \(3n_*+24+2d\ge30\).

* **Section 4.2** (good potentials). (H) with \(t=A^{-\beta/(4K_0)}\) gives (4.6) and (4.7) for \(N\ge N_0\).

* **Section 4.3** (sets of logarithmic diameter). In (R3) the number of the \(j\) with \(|j-k|\le\ell\varrho_k\) is at most \((2\ell\varrho_k+1)^d\le Ca_k^{-\beta}\). (R1), (R2) and (R4) use only (4.3), diameters and the triangle inequality.

* **Sections 4.4 and 4.5** (polynomials and series). \(U=(\varphi_j(x))\) is a real orthogonal matrix. This is the real orthonormal basis in (H). In Lemmas 5 and 6 monomials and pairs of monomials are counted with (R3).

* **Section 5.1** (the Hamiltonian). The restriction of \(T\) to \(\Lambda\times\Lambda\) is real and symmetric; its form is not used. (5.3) and (5.5) follow from (4.6) and convergent sums over \(x\in\mathbb Z^d\). \(|G_j|\ge a_j^\beta\) is the second inequality in (4.6), together with (2).

* **Section 5.2** (first normal form). The dimension is contained in the choice (5.7) of \(K_1\). The divisors are \(l\cdot\lambda\) with \(l=\mathbf a-\mathbf a'\), \(\sum_il_i=0\) and \(|l|\in\{2,4\}\). For these the third inequality in (4.6) is used, with (R3) for the factor \((1+\varrho_k)^{K_0}\). Other divisors do not occur.

* **Sections 6.1–6.4** (effective potential, boxes). (6.1) uses (4.4). Lemma 8 uses (5.5), (R2), (R4), a sum over \(x\in\mathbb Z^d\), and \(\frac12\gamma_0C_0\ge20\). In Lemma 9 the number of the terms is \(\prec1\) by (R3). The boxes of potentials and of actions are products over the sites, and the position of the sites plays no role.

* **Section 6.5** (first exclusion). In (1) the distance of \(j\) to a maximum point of \(|\varphi_j|\) is estimated by the first two inequalities in (4.6). In (1), (2), (3) and for the volume of \(\mathcal U^+\) there are sums \(\sum_xa_x^{p}\) with \(p\ge\frac1{64}\), see Section 4.1. In (3) the number of the \(l\) with \(0<|l|\le L\), \(\operatorname{supp}l\in\mathcal R_L\) and \(j\in\operatorname{supp}l\) is at most \(C(2L\varrho_j+1)^{dL}\prec1\).

* **Section 7.1** (quasi-norms). The two lemmas quoted from [A] hold for an arbitrary finite index set, with absolute constants.

* **Section 7.2** (polar coordinates). In Lemma 11(b) a monomial of \(P^>\) contains at most four sites. One of them is \(k\), the others have at most the distance \(R\) from it. So there are at most \(C(1+R)^{4d}\) monomials for given \(k,R\). By (4.8) \(a_k^{\gamma_0C_0/40}=a_k^{3n_*+24+2d}\), which gives the convergent sum \(\sum_ka_k^{23+2d}\). For \(T_2\) the choice (5.7) gives the same sum.

* **Section 7.3** (new coordinates). Lemma 12 and (7.11) use (R1)–(R3), (5.5) and Lemma 9.

* **Section 8** (second normal form). The dimension is contained in the choice (8.1) of \(K_2\), which is used for the sum over \(k\) in (8.5). The divisors \(l\cdot\omega^B\) are bounded from below by property (3) of Lemma 10.

* **Sections 9.1 and 9.2** (the torus in finite volume). Theorem D is Theorem 3 of [D]. It is a statement about an arbitrary finite set \(\Lambda\), and its constants do not depend on \(\Lambda\) (see Remark 2 after that theorem in [D]). Its proof uses Sections 4.1 to 4.4 of [B]. They, too, are about an arbitrary finite set, with absolute constants. The integers \(n_l\) are chosen for the \(l\) in the countable set \(\mathbb Z^J_{\rm fin}\).

* **Section 9.3** (frequencies). (9.10) uses (R4), (5.5), (4.3), (4.8) and sums over \(\mathbb Z^d\).

* **Section 10.1** (limit \(N\to\infty\)). As \(T\) has finite range, the eigenvalue equation and the equation of motion at a site contain only finitely many terms. All sums are dominated by (10.1) and (4.4). The limit basis is complete because \(\sum_j\varphi_j(x)^2=1\) passes to the limit. The set \(\mathcal L_X\) is finite, because \(I_i\to0\) for \(|i|\to\infty\).

* **Section 10.2** (probability). \(\sum_x2a_x^{1/2}\le CA^{1/2}\).

* **Section 10.3** (solution, no spreading). The ball \(\{|y-x|\le R\}\) has at most \((2R+1)^d\) sites. As \(\sqrt2\,(\frac23)^d\le\frac{2\sqrt2}3<1\), for large \(R\) this gives the factor \((3R)^d\) for \(|\mathcal K_x(\theta)|\) and \((3R_x)^{2d}\) in (5). For the second inequality in (5) one uses that the power \((3R_x)^{2d}\) of the logarithm is smaller than \(a_x^{-1/200}\) for small \(A\), and that \(8\rho_0/\gamma_0\le10^{-4}\). The lower bound contains the factor \((2r+1)^{d/2}\), which is absorbed in the same way.

* **Section 10.4** (eigenfunctions of \(H_V\) in infinite volume). Lemma 16 compares the bases for \(V\) and \(V^0\). It uses (4.6) for both potentials, and there the third inequality only for \(|l|=2\). It uses also (4.3), (4.8), the orthogonality of the matrix \((\langle\psi_k,\varphi_i\rangle)\), and (R3). No theorem about localisation in infinite volume is quoted: the basis for \(H_V\) comes from the limit in Lemma 14.

* **Section 10.5** (choice of \(\beta\) and \(\ell_*\)). All numbers which are chosen there depend only on \(d\), and not on \(K_0\) and \(\gamma_0\).

* **Further places.** Section 6.3: the number of the \(\eta_j\) in \(h_x\) is \(\prec1\) by (R3). Section 8: the number of the sites at a logarithmic distance from \(k\), which is used with Lemma 6 and in (8.3), is \(\prec1\) by (R3). Section 10.3: \(\sum_xa_x^{1-6\beta}<\infty\) gives the continuity of \(\mathcal K\) in \(\ell^2(\mathbb Z^d)\). Section 10.4: in (10.3), (10.7), (10.8) and in the proof of (d) there are sums over \(i,x\in\mathbb Z^d\) with rates of at least \(\gamma_0/8\), see (4.4).

So with Proposition 3 the constants depend on the following. \(M_0=\max(4K_0/\beta,200d)\) with \(K_0=56d+41\) depends only on \(d\). \(\rho_0=\beta/(\ell_*C_0)\) depends only on \(d\) and \(\gamma_0\), so only on \(d\) and \(W\). As \(r_T=1\) here, \(C_1,c_1,A_0\) depend only on \(d,W,b_*,C_{\mathfrak a}\).

## 4. The quoted theorems, their checks, and credits

### 4.1 Input 1

[Tor] considers \(H=\varepsilon\Delta+V\) on \(\mathbb Z^d\), \((\Delta u)_x=\sum_{|y-x|_1=1}u_y\). The \(V_x\) are independent, not necessarily identically distributed. Each \(V_x\) has a density which is bounded by \(D_0\), and \(|V_x|\le V_*\) with \(V_*\ge1\) ((1.1) there).

**Proposition 1(a) of [Tor], with the constants from its proof.** *Let \(d\ge1\) and \(0<32\,d^2D_0|\varepsilon|<1\). For every cube \(\Lambda=\{|x|\le R\}\) and all \(x,y\in\Lambda\)*

\[ \mathbb E\sum_n|\psi_n(x)||\psi_n(y)|\le C_{\rm loc}\,e^{-\mu_*|x-y|_1},\qquad\mu_*=\log\frac1{2d\,(8D_0|\varepsilon|)^{1/2}},\qquad C_{\rm loc}=D_0(2V_*+4d|\varepsilon|), \]

*where \((\psi_n)\) is an orthonormal basis of real eigenvectors of \(H_\Lambda\).*

The proposition is stated there for cubes and rings, and the proof in Section 2.2 of [Tor] is for all finite sets. The constants are given in the first lines of this proof. In our case \(\varepsilon=1\), \(D_0=1/W\), \(V_*=W\). The condition is \(32d^2<W\), and

\[ \mu_*=\log\Bigl(\frac W{32d^2}\Bigr)^{1/2}=\mu,\qquad C_{\rm loc}=2+\frac{4d}W\le3 . \]

As \(|x-y|_1\ge|x-y|\), this is (11).

### 4.2 Input 2

[Eig] considers the same operator, with \(\varepsilon\ne0\), under the assumption (D): the \(V_x\) are independent, and \(V_x\) has a density \(\rho_x\) with \(0\le\rho_x\le\rho\) which vanishes outside of an interval \([-W_*,W_*]\), where \(\rho\) and \(W_*\ge1\) do not depend on \(x\). (The number \(W_*\) is called \(W\) there.) A set \(\Lambda\subset\mathbb Z^d\) is called \(\ell\)-regular if every point of \(\Lambda\) lies in a cube of side \(\ell\) that is contained in \(\Lambda\).

**Theorem 3(iv) of [Eig], first part.** *Let \(m\ge1\), \(0<s<\frac14\) and \(\beta>2m+5\). There are a number \(L_0=L_0(m,d,s,\beta)\in\mathbb N\) and a constant \(C\), which depends only on \(m,d,\varepsilon,W_*,\rho,s,\beta\), such that for every finite \(L_0\)-regular set \(\Lambda\subset\mathbb Z^d\), \(c\in\mathbb R^m\) with \(|c|\ge1\), \(c_0\in\mathbb R\) and \(\eta>0\)*

\[ \mathbb P\bigl(|c_1E_1+\dots+c_mE_m-c_0|\le\eta\text{ for some distinct eigenvalues }E_1,\dots,E_m\text{ of }H_\Lambda\bigr)\le C\,\bigl(|\Lambda|^\beta\eta\bigr)^s . \]

This part of the theorem does not assume localisation, and \(\varepsilon\) need not be small. We use it with \(\varepsilon=1\), \(\rho=1/W\), \(W_*=\max(1,W)\), \(s=\frac15\), \(\beta=14>2\cdot4+5\), \(c_0=0\) and \(m\in\{2,3,4\}\). A set that is \(\ell\)-regular is \(\ell'\)-regular for all \(\ell'\le\ell\). So we can take for \(L_0\) the largest of the three numbers \(L_0(m,d,\frac15,14)\); it depends only on \(d\). For \(c\in\mathbb Z^m\setminus\{0\}\) the maximum norm is at least \(1\). So we obtain (12). In the theorem "distinct" means pairwise different, and the \(m\)-tuples are ordered. The bound does not need that \(\Lambda\) is a cube. We use it for the products of intervals \(B(x,r)\).

**Lemma 13 of [Eig]** (Minami; Combes, Germinet and Klein) contains the statement that almost surely all eigenvalues of \(H_\Lambda\) are simple, for every finite \(\Lambda\).

### 4.3 Which checks these theorems have had

This is taken from the sections "Provenance" of the two papers. There are two kinds of checks: audits, i.e. complete checks by other AI agents whose task was to find errors, and new proofs by AI agents which had seen only the statement.

* *Proposition 1(a) of [Tor]* has had both kinds of checks. The explicit condition \(32d^2D_0|\varepsilon|<1\) was found by the agent that audited a first version of this part, and another agent proved the proposition again from the statement, with the same constants. A third agent read the proof in the final text.
* *Theorem 3(iv) of [Eig]* has only been audited. It was audited first by an agent that had no part in it, and then, together with the whole paper, by the agent that had found it. In addition one of the auditors of [Tor] and the coordinating AI agent read the complete proof. No error was found. There is no independent reconstruction of this theorem from its statement. (A related bound has a different proof in another text of this collection, see "Eigenvalues" in Section 4.4; it is not sufficient here.) So the Theorem of the present note depends on a theorem which has passed only one of the two kinds of checks.
* *[G]* says in the first paragraph of the version that is published in this folder which checks it has had. It uses two lemmas of [A] and Theorem 3 of [D], and through the latter Sections 4.1 to 4.4 of [B]. The first paragraphs of [A], [B] and [D] say which checks these texts have had.

For this note its author has read the complete proofs of Proposition 1(a) of [Tor] and of Theorem 3(iv) of [Eig], with all lemmas on which they depend, has derived every step again, and has found no error. This is one more audit, and not an independent proof. One of the auditors of this note has done the same, with the same result (`AUDIT-FIXED-HOPPING-HIGHER-DIMENSION-A.md`, Section 4). All these texts were generated by AI, and most or all of the agents use the same AI model, so common errors are possible. No human has checked the texts.

### 4.4 What is due to others

* *Localisation at large disorder.* The proof of Proposition 1(a) in [Tor] uses the method of fractional moments of M. Aizenman and S. Molchanov, Localization at large disorder and at extreme energies: an elementary derivation, Comm. Math. Phys. 157 (1993), 245–278.

* *Labels.* The marriage theorem is due to P. Hall, On representatives of subsets, J. London Math. Soc. 10 (1935), 26–30. A. Elgart and A. Klein, An eigensystem approach to Anderson localization, J. Funct. Anal. 271 (2016), 3465–3512, arXiv:1509.08521v2 (Sections 1, 4, 6 and Appendix C), used it before to label the eigenvectors of the Anderson model in a box by the sites of the box, and they check Hall's condition in a similar way, with a trace.

* *Eigenvalues.* The estimate for two eigenvalues is due to N. Minami, Local fluctuation of the spectrum of a multidimensional Anderson tight binding model, Comm. Math. Phys. 177 (1996), 709–725; see also J.-M. Combes, F. Germinet and A. Klein, Generalized eigenvalue-counting estimates for the Anderson model, J. Stat. Phys. 135 (2009), 201–216, arXiv:0804.3202. The estimate for combinations of three and four eigenvalues in every dimension is the one of [Eig]. Another AI agent has proved a bound of this kind in a different way: the potential is varied at one site that is far from all centres, and a Remez inequality is used. This is Proposition 2 of `RESULT-GENERAL.md` in the folder `targets/p189` (audited; `AUDIT-GENERAL-A.md` there). It is true in every dimension under a hypothesis on localisation, which is proved there for \(W>64d^2\). For a cube of large radius \(r\) it gives, with probability at least \(1-r^{-A}\), the lower bound \(r^{-C_*m^2}\) for all integer combinations with \(0<\sum_i|k_i|\le m\) of eigenvalues whose eigenvectors have their centres in the inner half of the cube. The number \(C_*\) depends on \(A\), \(d\) and \(W\). For (H) we need also the boxes \(B(x,r)\) at the boundary of \(\Lambda_N\), and in order that \(M_0\) depends only on \(d\) we need an exponent that does not depend on \(W\). Therefore we use [Eig]. Two more notes in the folder `targets/p189` contain bounds of this kind: `NOTE-HIGHER-DIMENSIONS.md`, Theorem 1 (\(d\ge2\), centres in the inner half of the cube, constants that depend on \(W\)), and `NOTE-SHARP-DENOMINATORS.md`, Theorem A(b) (Jacobi matrices, so \(d=1\)). The second one has another proof, and with other exponents it would be sufficient for Step 3 in Section 2.3 if \(d=1\). Earlier results on such combinations are described in [Eig], Section 1.7, and in [G], Section 12.

* *Solutions for all times in dimension \(d\ge2\).* An early work on this question is J. Fröhlich, T. Spencer and C. E. Wayne, Localization in disordered, nonlinear dynamical systems, J. Stat. Phys. 42 (1986), 247–274. We could not read it. According to its summary (zbMATH Open, Zbl 0629.60105) it proves for some models of disordered anharmonic crystals that with large probability there are vibrations of finite energy which lie on infinite-dimensional compact invariant tori and remain localised for all times, and its techniques "extend to other systems, such as disordered, nonlinear Schrödinger equations". As described by X. Yuan, arXiv:1212.4559v1, pp. 1–3, the theorem holds on \(\mathbb Z^d\) for every \(d\), for a diagonal linear part with weakly correlated frequencies, nonlinear couplings of short range and actions near \(\exp(-|j|^{d+\alpha})\). It gives a torus near given actions; it does not say that given data lie on a torus. According to Yuan, who refers to Section 4.2 of the paper, it "can also be applied to the discrete nonlinear Schrödinger equation with a random potential"; the equation which he writes contains the hopping, and its nonlinear term is of convolution type. We do not know what is proved in that section. H. Cong, Z. Liu, Z. Zhang and J. Zhao, J. Stat. Phys. 193 (2026), Paper No. 132, construct tori of full dimension for every fixed diagonal linear part, if \(\sum_jI_j^2\) is added to the Hamiltonian; the actions \(I_j\) are the parameters (as described in [Tor]). We do not know whether the theorems of these two papers can be applied to the equation (1); see [Tor], Section 1.5. Solutions of the form \(\varphi(x)e^{-\mathrm iEt}\), localised and periodic in time: C. Albanese and J. Fröhlich, Comm. Math. Phys. 116 (1988), 475–502, and both with T. Spencer, Comm. Math. Phys. 119 (1988), 677–699 (as quoted by Bourgain and Wang, arXiv:0805.4632v1, p. 4). Quasi-periodic solutions with finitely many frequencies, for small hopping and small nonlinearity: J. Bourgain and W.-M. Wang, arXiv:0805.4632; with a fixed potential and the amplitudes as parameters: W. Liu and W.-M. Wang, Comm. Math. Phys. 405 (2024), Paper No. 272 (for \(d\ge2\) as quoted in [Eig], Section 1.7), and, for small hopping that decreases exponentially in space, J. Geng, Y. Sun and W.-M. Wang, Potential Anal. 65 (2026), no. 1, paper 5 (as quoted in its review in zbMATH Open). Two more papers construct quasi-periodic solutions; we know only their abstracts, and there we do not see the dimension: J. Geng, Y. Sun and W.-M. Wang, J. Math. Phys. 64 (2023), 032701, and W.-M. Wang, Canad. Math. Bull. (2026), doi 10.4153/S0008439526102884 (solutions of order one). Theorem 1 of [Tor] constructs almost periodic solutions on tori of full dimension for almost every potential, in the same range of the disorder. These are special solutions, whose actions decrease faster than every power of \(|x|\); the data there are not typical for a measure as in Section 1.1.

* *Long times.* H. Cong, Y. Shi and X. Wu, J. Stat. Phys. 191 (2024), Paper No. 116, prove localisation for long times on \(\mathbb Z^d\), for small hopping and a small nonlinear term (as quoted in [Eig], Section 1.7). Results of this collection for hopping of fixed size, if \(d\ge2\) at large disorder, are Theorem 7 of [Eig] and Theorem B of `RESULT-GENERAL.md` in the folder `targets/p189`.

As far as we know, and with the reservations about the papers of Fröhlich, Spencer and Wayne and of Cong, Liu, Zhang and Zhao, there was no proof for the equation (1) in dimension \(d\ge2\) that the solutions stay localised near their initial profile for all times, or that they lie on invariant tori, on a set of data of nearly full measure. (Data of large amplitude cannot spread to arbitrarily small amplitudes, by the conservation of norm and energy: Kopidakis, Komineas, Flach and Aubry, arXiv:0710.2621v1, pp. 1–2.) We searched for such results on 30 December 2026 and found none; this does not prove that there are none. We do not claim that the method is new: the proof of the Theorem is that of [G], and the present note verifies its hypothesis with known tools and with the estimate of [Eig].
