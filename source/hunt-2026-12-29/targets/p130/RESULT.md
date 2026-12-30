*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two independent AI agents audited this text and divided it: `AUDIT-1.md` (Sections 2 to 4, the abstract theorem) and `AUDIT-2.md` (Sections 1 and 5 to 9). The sha256 of the original file is ea2064f798f04667cfd05119601d3c44870bafdae43d36a882d5faebefd8502f. Only this heading was added. Both reports find the theorems correct. The corrections that they and the author's own reader asked for (missing half-lines, attribution, wording, references) are in `CORRECTIONS.md` and have to be read together with this text. In particular: Theorem 2 excludes solutions that stay close to the **prescribed** actions; it does not exclude tori with actions of comparable size, and the coupling of Theorem 2 has such tori for every power (item 2 of `CORRECTIONS.md`). The words "verdict", "target (a)", "target (b)" and "task" belong to an internal list and can be ignored. The proof is unrefereed and has not been checked by a human.*

---

# Full-dimensional tori with polynomially decaying actions for lattice Hamiltonians with random frequencies: existence for every power above the borderline of summability, and failure below it

## 0. Summary

**Verdict for target (a) (the lattice problem of Bourgain's remark of 2004): SOLVED-CLAIM.** Target (b) (NLS with a potential) is not treated here.

Bourgain (Russian Math. Surveys 59:2 (2004), p. 243, formulas (3.24)–(3.28)) considers

\[ H(q,\bar q)=\sum_{j\in\mathbb Z}V_j|q_j|^2+\varepsilon\sum_j(\bar q_jq_{j+1}+q_j\bar q_{j+1})+\delta\sum_{j}\prod_{k\in S_j}q_k^{n_k}\bar q_k^{n_k'},\qquad S_j\subset[j-C,j+C],\quad \sum n_k=\sum n'_k,\quad 4\le\sum(n_k+n_k')<C, \]

with \((V_j)\) i.i.d. He recalls that Fröhlich–Spencer–Wayne constructed tori of full dimension for \(\varepsilon=0\) (no linear hopping) under the condition \(I_j<e^{-|j|^{1+\tau}}\) on the actions, that Pöschel weakened this to \(I_j<e^{-(\log|j|)^{1+\tau}}\), and adds: "the problem is apparently open under the assumption of polynomial decay". In 2006 (Illinois J. Math. 50, p. 184) he repeats: "the case of polynomial decay rate remains open".

We prove for exactly this class (\(\varepsilon=0\), finite range, bounded degree, one coupling constant for all sites, \(V_j\) i.i.d. uniform), in every dimension \(d\) and without gauge invariance:

* **Theorem 1.** If the coupling has order \(2r+2\) at the origin (\(r=1\): quartic) then for every \(M>d/r\) and all small coupling constants there is, with probability close to one, an invariant torus of full dimension with linear flow, rationally independent frequencies and actions \(|z_j|^2=|j|^{-M}(1+o(1))\) uniformly in \(j\). For quartic couplings on \(\mathbb Z\) this is every \(M>1\). More generally the actions \(I_j\) may be prescribed as any sequence with bounded ratios of neighbours and \(\sum_jI_j^{\vartheta r}<\infty\) for some \(\vartheta<1\).
* **Corollary 1.** For a fixed Hamiltonian (coupling constant \(1\)) and almost every \(v\) such tori exist with actions \(|z_j|^2=A|j|^{-M}(1+O(A^{c}))\) for *all* sufficiently small amplitudes \(A\).
* **Theorem 2.** The power \(d/r\) is sharp for prescribed power laws: for an explicit coupling of the same class (nearest neighbour, gauge invariant), for almost every \(v\) and every coupling constant \(\varepsilon\in(0,1]\), no solution at all stays near the actions \(I_j=|j|^{-M}\) if \(0<M\le d/r\).

The proof of Theorem 1 is a KAM iteration in \(\ell^{s}\)-quasi-norms, \(s=1/10\), of the Fourier–Taylor coefficients. Terms with too small divisors are postponed, and the sum over all postponed terms is controlled by a conditional expectation; no union bound over the infinitely many resonances, and hence no "approximation function" in the sense of Rüssmann and Pöschel, is needed. This is what removes the barrier \(e^{-(\log|j|)^{1+\tau}}\). A finite-order normal form, made before the iteration, brings the condition down to the summability of \(\sum_jI_j^{\vartheta r}\).

## 1. Setting and results

### 1.1 The systems

Let \(d\ge1\), \(J=\mathbb Z^d\), \(|j|=\max_a|j_a|\), \(w_j=\max(1,|j|)\), \(B(x,R)=\{j:|j-x|\le R\}\). The numbers \(v=(v_j)_{j\in J}\) are independent random variables, uniformly distributed on \([0,1]\); \(\mathbb P\) is their law on \([0,1]^J\).

Let \(2r\in\{1,2,3,\dots\}\), \(R,D\in\mathbb N\). We denote by \(\mathcal P=\mathcal P(d,r,R,D)\) the set of all formal sums \(P=\sum_{x\in J}P_x\), where \(P_x\) is a real valued polynomial in the variables \(z_j,\bar z_j\), \(j\in B(x,R)\), of degree at most \(D\), without terms of degree less than \(2r+2\), and with coefficients of modulus at most \(1\). We consider

\[ H=\sum_{j\in J}v_j|z_j|^2+\varepsilon P(z,\bar z),\qquad \mathrm i\,\dot z_j=\frac{\partial H}{\partial\bar z_j}=v_jz_j+\varepsilon\,\frac{\partial P}{\partial\bar z_j}(z,\bar z)\qquad(j\in J). \tag{1.1}\]

The right hand side of the \(j\)-th equation is a polynomial in finitely many variables. A solution is a function \(z:\mathbb R\to\mathbb C^J\) whose components are \(C^1\) and satisfy (1.1). The couplings in (3.24)–(3.26) of Bourgain's survey (with \(\varepsilon=0\) there, i.e. without linear hopping, and made real) belong to \(\mathcal P\) with \(d=1\), \(r=1\), up to a constant factor.

### 1.2 The actions

We prescribe a sequence \(I=(I_j)_{j\in J}\), \(0<I_j\le1\), and assume that there are constants \(C_0\ge1\) and \(\vartheta\in[\frac12,1)\) with

\[ I_j\le C_0I_k\ \text{ if }|j-k|\le1,\qquad \sum_{j\in J}I_j^{\vartheta r}\le C_0. \tag{1.2}\]

(The restriction \(\vartheta\ge\frac12\) is harmless because \(I_j\le1\).) *Example:* \(I_j=w_j^{-M}\) satisfies (1.2) for some \(C_0,\vartheta\) if and only if \(M>d/r\).

\(\mathbb T=\mathbb R/2\pi\mathbb Z\); \(\mathbb T^J\) and \(\mathbb C^J\) carry the product topology. \(\mathbb Z^J_{\rm fin}\) is the set of finitely supported \(l\in\mathbb Z^J\), \(|l|=\sum_j|l_j|\).

### 1.3 Theorems

**Theorem 1.** *Let \(d,r,R,D,C_0,\vartheta\) be given and \(c=\min(1-\vartheta,\frac25)\). There are \(C\ge1\) and \(\varepsilon_0>0\), depending only on these numbers, with the following property. For every \(P\in\mathcal P\), every \(I\) with (1.2) and every \(0<\varepsilon\le\varepsilon_0\) there is a Borel set \(\mathcal G\subset[0,1]^J\) with*

\[ \mathbb P(\mathcal G)\ge1-C\varepsilon^{1/100} \]

*such that for every \(v\in\mathcal G\) there are \(\omega\in\mathbb R^J\) and functions \(g_j:\mathbb T^J\to\mathbb C\) such that the map*

\[ K:\mathbb T^J\to\mathbb C^J,\qquad K_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}\bigl(1+g_j(\theta)\bigr), \]

*satisfies:*

*(i) for every \(\theta\in\mathbb T^J\) the function \(t\mapsto K(\theta+t\omega)\), \(t\in\mathbb R\), is a solution of (1.1);*

*(ii) \(|\omega_j-v_j|\le C\varepsilon\) for all \(j\), and \(l\cdot\omega\ne0\) for all \(l\in\mathbb Z^J_{\rm fin}\setminus\{0\}\);*

*(iii) \(g_j(\theta)=\sum_{l\in\mathbb Z^J_{\rm fin}}g_{j,l}e^{\mathrm il\cdot\theta}\) with \(\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le C\varepsilon^{c}\); in particular \(\bigl||K_j(\theta)|^2/I_j-1\bigr|\le 3C\varepsilon^c\) for all \(j\) and \(\theta\);*

*(iv) \(K\) is continuous and injective; hence \(K(\mathbb T^J)\) is a compact invariant set homeomorphic to \(\mathbb T^J\), and each orbit in it is dense in it;*

*(v) every component of \(t\mapsto K(\theta+t\omega)\) is an almost periodic function which extends to a bounded holomorphic function in the strip \(|\mathrm{Im}\,t|<\frac13\).*

So the actions are prescribed (they are the centre of the expansion), the frequencies follow \(v\), and no counterterm is used. For fixed \(I\) the exceptional set of \(v\) depends on \(I\), \(P\) and \(\varepsilon\).

**Corollary 1.** *Let \(P\in\mathcal P\) and \(M>d/r\). There is \(c_2=c_2(d,r,M)>0\) such that for almost every \(v\in[0,1]^J\) there are \(A_0(v)>0\) and \(C\) with the following property: for every \(A\in(0,A_0(v))\) the system \(\mathrm i\dot z_j=v_jz_j+\partial P/\partial\bar z_j\) (coupling constant \(1\)) has an invariant torus with the properties (i), (iv), (v), with rationally independent frequencies, \(|\omega_j-v_j|\le CA^r\), and with*

\[ \sup_{j\in J}\,\sup_{\theta}\Bigl|\frac{|z_j|^2}{A\,w_j^{-M}}-1\Bigr|\le CA^{c_2}\quad\text{on the torus}. \]

**Theorem 2.** *Let \(r\ge1\) be an integer, \(e_1\) the first unit vector, \(J_0=\{x\in\mathbb Z^d:x_1\text{ even}\}\) and*

\[ P(z,\bar z)=\sum_{x\in J_0}\bigl(|z_x|^2+|z_{x+e_1}|^2\bigr)^r\bigl(z_x\bar z_{x+e_1}+\bar z_xz_{x+e_1}\bigr). \]

*Let \(0<I_j\le1\), \(I_j\to0\) and \(I_{j+e_1}/I_j\to1\) as \(|j|\to\infty\), and \(\sum_jI_j^r=\infty\) (for instance \(I_j=w_j^{-M}\) with \(0<M\le d/r\)). There is \(\kappa_0=\kappa_0(r)\in(0,\frac14]\) such that for almost every \(v\in[0,1]^J\) and every \(\varepsilon\in(0,1]\) the system (1.1) has no solution \(z:[0,\infty)\to\mathbb C^J\) with*

\[ (1-\kappa_0)I_j\le|z_j(t)|^2\le(1+\kappa_0)I_j\qquad\text{for all }j\in J,\ t\ge0 . \]

*More precisely, almost surely for every \(\varepsilon\in(0,1]\) there are infinitely many \(x\in J_0\) such that every solution violates these inequalities at \(x\) or \(x+e_1\) at some time \(t\le 2/(\varepsilon I_x^r)\).*

(\(P\) is real, gauge invariant, of nearest neighbour type and homogeneous of degree \(2r+2\); \(2^{-r}P\in\mathcal P(d,r,1,2r+2)\).) Thus within the class of Bourgain's question the power \(M=d/r\) separates the prescribed power laws for which Theorem 1 holds for all couplings from those for which it fails.

## 2. Quasi-norms, weights, flows

Throughout the paper

\[ s:=\tfrac1{10},\qquad c_s:=\sum_{q\ge1}(q!)^{-s}<\infty . \]

\(\Lambda\) is a finite set, \(0<I_j\le1\) for \(j\in\Lambda\). "Absolute constant" means a constant which depends on nothing (\(s\) is fixed); in particular it does not depend on \(\Lambda\) or on the \(I_j\). In Sections 2–4 the letter \(C\) denotes absolute constants, which may change from line to line.

### 2.1 Series

The variables are \(\theta\in\mathbb T^\Lambda\), \(y\in\mathbb R^\Lambda\) and parameters \(\xi\in[-1,1]^\Lambda\), and their complex extensions. For \(\lambda=(l,m,\alpha)\in\mathbb Z^\Lambda\times\mathbb N_0^\Lambda\times\mathbb N_0^\Lambda\) let

\[ e_\lambda=e^{\mathrm il\cdot\theta}y^m\xi^\alpha,\qquad |\lambda|=\sum_j(|l_j|+m_j+\alpha_j),\qquad \operatorname{supp}\lambda=\{j:(l_j,m_j,\alpha_j)\ne0\}, \]

and write \(\lambda\ni k\) for \(k\in\operatorname{supp}\lambda\). We have \(e_\lambda e_\mu=e_{\lambda+\mu}\), \(|\lambda+\mu|\le|\lambda|+|\mu|\), \(\operatorname{supp}(\lambda+\mu)\subset\operatorname{supp}\lambda\cup\operatorname{supp}\mu\). We consider series \(F=\sum_\lambda F_\lambda e_\lambda\) with \(\sum_\lambda|F_\lambda|^se^{s\sigma|\lambda|}<\infty\) for some \(\sigma\ge0\). Since \(0<s<1\),

\[ \sum_\lambda|F_\lambda|e^{\sigma|\lambda|}\le\Bigl(\sum_\lambda|F_\lambda|^se^{s\sigma|\lambda|}\Bigr)^{1/s}, \tag{2.1}\]

so \(F\) converges absolutely and uniformly on \(D_\sigma=\{|\mathrm{Im}\,\theta_j|\le\sigma,\ |y_j|\le e^\sigma,\ |\xi_j|\le e^\sigma\ (j\in\Lambda)\}\) and is holomorphic in the interior. The *degree* of \(e_\lambda\) is \(|m|=\sum_jm_j\). \(F\) is called *real* if it is real for real arguments, that is \(F_{(-l,m,\alpha)}=\overline{F_{(l,m,\alpha)}}\).

We shall repeatedly use, for integers \(n\ge1\) and \(0<\delta\le1\),

\[ n^s\le n\le\frac{1}{es\delta}e^{s\delta n}\le\frac{4}{\delta}e^{s\delta n}. \tag{2.2}\]

### 2.2 Weights

Let \(p,q:\Lambda\to(0,\infty)\). The *weight generated by \(p\) and \(q\)* is the function \(W\) of non-empty sets \(A\subset\Lambda\), and the *relative weights* are the functions \(W_k\) (\(k\in\Lambda\)) of sets \(A\subset\Lambda\),

\[ W(A)=\max_{j\in A}p_j\cdot\max_{j\in A}q_j,\qquad W_k(A)=\frac{W(A\cup\{k\})}{W(\{k\})}=\max_{j\in A\cup\{k\}}\frac{p_j}{p_k}\cdot\max_{j\in A\cup\{k\}}\frac{q_j}{q_k}\ \ge1. \]

Both are nondecreasing in \(A\), \(W_k(\emptyset)=1\), and \(W(A)=W(\{k\})W_k(A)\) if \(k\in A\). Moreover

\[ W(A\cup B)\le W(A)\,W_k(B)\ \text{ if }k\in A;\qquad W_j(A\cup B)\le W_j(A)\,W_k(B)\ \text{ if }k\in A\cup\{j\}. \tag{2.3}\]

*Proof.* If \(k\in A\) then \(\max_Bp\le p_k\max_{B\cup\{k\}}(p/p_k)\le\max_Ap\cdot\max_{B\cup\{k\}}(p/p_k)\), and the last factor is \(\ge1\); hence \(\max_{A\cup B}p\le\max_Ap\cdot\max_{B\cup\{k\}}(p/p_k)\). The same holds for \(q\); multiply. The second inequality is the first one for \(A\cup\{j\}\), divided by \(W(\{j\})\). ∎

We write \(W(\lambda)\) for \(W(\operatorname{supp}\lambda)\), and similarly \(W_k(\lambda),W_k(l),W_k(\alpha)\).

### 2.3 Quasi-norms

For a weight \(W\), \(k\in\Lambda\), \(\sigma\ge0\) put

\[ [F]_{W,\sigma}=\sum_{\lambda\ne0}|F_\lambda|^sW(\lambda)e^{s\sigma|\lambda|},\qquad \langle F\rangle_{W,k,\sigma}=I_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|}, \]
\[ |f|_{W,k,\sigma}=\sum_{\lambda}|f_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|}\quad(\lambda=0\text{ included}). \]

\([\cdot]\) is the *global* and \(\langle\cdot\rangle\) the *local* quasi-norm of Hamiltonians; \(|\cdot|_{W,k,\sigma}\) will be used for the \(k\)-th components of maps. They are subadditive, and by (2.3) (with \(j=k\)) and \((\sum x_i)^s\le\sum x_i^s\)

\[ |fg|_{W,k,\sigma}\le|f|_{W,k,\sigma}|g|_{W,k,\sigma}. \tag{2.4}\]

Since \(W(\lambda)=W(\{k\})W_k(\lambda)\) for \(\lambda\ni k\),

\[ \sum_{\lambda\ni k}|F_\lambda|^sW(\lambda)e^{s\sigma|\lambda|}=W(\{k\})I_k^s\langle F\rangle_{W,k,\sigma};\qquad\text{in particular }\ \langle F\rangle_{W,k,\sigma}\le[F]_{W,\sigma}\ \text{ if }W(\{k\})\ge I_k^{-s}. \tag{2.5}\]

*Series in \(t\).* If the coefficients depend on \(t\) through power series, \(F=\sum_{n\ge0}t^nF^{[n]}\), we *define* the quasi-norms by summing also over \(n\): \([F]:=\sum_n[F^{[n]}]\), and so on. (2.4) remains true. For \(|t|\le1\) the value \(F(t)\) has at most this quasi-norm. If \(\psi:[0,1]\to\mathbb R\), \(|\psi|\le1\), then \(\int_0^1\psi(t)F(t)\,dt\) has at most this quasi-norm, because \(|\int_0^1\psi t^ndt|\le1\); and the primitive \(\int_0^tF\) has at most this quasi-norm, because \(t^n\) is replaced by \(t^{n+1}/(n+1)\).

### 2.4 Hamiltonian flows

The Hamiltonian equations of \(F(\theta,y,\xi)\) with respect to the form \(\sum_kI_kdy_k\wedge d\theta_k\) are

\[ \dot\theta_k=I_k^{-1}\partial_{y_k}F,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}F\qquad(k\in\Lambda), \tag{2.6}\]

\(\xi\) being a parameter. Let \(\varphi_F^t\) be the flow and \(\{F,G\}=\sum_kI_k^{-1}(\partial_{\theta_k}F\,\partial_{y_k}G-\partial_{y_k}F\,\partial_{\theta_k}G)\). Then \(\frac{d}{dt}\,G\circ\varphi^t_F=\{G,F\}\circ\varphi_F^t\).

**Lemma 1 (substitution).** *Let \(0<\delta\le1\), \(\sigma\ge0\), let \(W\) be a weight and let \(a_k,b_k\) (\(k\in\Lambda\)) be series (possibly also in \(t\)) with \(|a_k|_{W,k,\sigma}\le u_k\), \(|b_k|_{W,k,\sigma}\le u_k\), where \(c_su_k\le s\delta/4\) for all \(k\). Let \(T(\theta,y,\xi)=(\theta+a,y+b,\xi)\). Then for every \(\mu\)*

\[ [e_\mu\circ T]_{W,\sigma}\le W(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (\mu\neq0),\qquad |e_\mu\circ T|_{W,j,\sigma}\le W_j(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (j\in\Lambda), \tag{2.7}\]
\[ [e_\mu\circ T-e_\mu]_{W,\sigma}\le\frac{4c_s}{s\delta}\Bigl(\sum_{k\in\operatorname{supp}\mu}u_k\Bigr)W(\mu)e^{s(\sigma+\delta/2)|\mu|},\qquad |e_\mu\circ T-e_\mu|_{W,j,\sigma}\le\frac{4c_s}{s\delta}\Bigl(\sum_{k\in\operatorname{supp}\mu}u_k\Bigr)W_j(\mu)e^{s(\sigma+\delta/2)|\mu|}. \tag{2.8}\]

*Proof.* Let \(\mu=(l,m,\alpha)\) and let \(\pm\) be the sign of \(l_k\). Put \(\eta_k^\pm=e^{\pm\mathrm ia_k}-1\). By (2.4) \(|\eta_k^\pm|_{W,k,\sigma}\le\sum_{q\ge1}(q!)^{-s}u_k^q\le c_su_k\) (note \(u_k\le1\)). We have

\[ e_\mu\circ T=e^{\mathrm il\cdot\theta}\xi^\alpha\prod_k(1+\eta_k^\pm)^{|l_k|}(y_k+b_k)^{m_k}=\sum_{(p,q)}\ \prod_k\binom{|l_k|}{p_k}\binom{m_k}{q_k}\ e^{\mathrm il\cdot\theta}y^{m-q}\xi^\alpha\prod_k(\eta_k^\pm)^{p_k}b_k^{q_k}, \]

the sum over all \(p,q\in\mathbb N_0^\Lambda\) with \(p_k\le|l_k|\), \(q_k\le m_k\); the term \(p=q=0\) is \(e_\mu\). Expand all factors \(\eta_k^\pm,b_k\) into monomials. A resulting monomial has its support in the union of \(\operatorname{supp}\mu\) and of the supports \(\nu\) of the chosen monomials of the factors, and each factor \(\eta_k^\pm\) or \(b_k\) which occurs has \(k\in\operatorname{supp}\mu\). Applying (2.3) once for every factor we see that the weight \(W\) of the resulting monomial is at most \(W(\mu)\prod W_k(\nu)\), the product over all factors. As binomial coefficients are \(\ge1\), \(\binom{\cdot}{\cdot}^s\le\binom\cdot\cdot\). Therefore the term \((p,q)\) contributes at most \(W(\mu)e^{s\sigma|\mu|}\prod_k\binom{|l_k|}{p_k}\binom{m_k}{q_k}(c_su_k)^{p_k+q_k}\) to \([e_\mu\circ T]_{W,\sigma}\). Summation over all \((p,q)\), respectively all \((p,q)\ne0\), gives with \(N_k=|l_k|+m_k\)

\[ [e_\mu\circ T]_{W,\sigma}\le W(\mu)e^{s\sigma|\mu|}\prod_k(1+c_su_k)^{N_k},\qquad[e_\mu\circ T-e_\mu]_{W,\sigma}\le W(\mu)e^{s\sigma|\mu|}\Bigl(\prod_k(1+c_su_k)^{N_k}-1\Bigr). \]

Let \(\Sigma=\sum_kN_kc_su_k\le\frac{s\delta}4|\mu|\). Then \(\prod_k(1+c_su_k)^{N_k}\le e^\Sigma\) gives (2.7), and \(e^\Sigma-1\le\Sigma e^\Sigma\), \(N_k\le|\mu|\le\frac4{s\delta}e^{s\delta|\mu|/4}\), \(N_k=0\) for \(k\notin\operatorname{supp}\mu\), give (2.8). For \(W_j\) the proof is the same, with the second inequality of (2.3). ∎

**Lemma 2 (flows).** *There are absolute constants \(c_1\in(0,1)\) and \(C\) with the following property. Let \(0<\delta\le1\), \(\sigma\ge0\), let \(W\) be a weight and let \(F\) satisfy \(\sup_k\langle F\rangle_{W,k,\sigma+\delta}\le c_1\delta^2\). Then for \(|t|\le1\) the flow \(\varphi_F^t(\theta,y,\xi)=(\theta+a(t),y+b(t),\xi)\) is defined on \(D_\sigma\) with values in \(D_{\sigma+\delta}\), \(a_k,b_k\) are power series in \(t\), and (the quasi-norms include the sum over the powers of \(t\))*

\[ |a_k|_{W,k,\sigma},\ |b_k|_{W,k,\sigma}\ \le\ C\delta^{-1}\langle F\rangle_{W,k,\sigma+\delta}\qquad(k\in\Lambda), \tag{2.9}\]
\[ [G\circ\varphi^t_F]_{W,\sigma}\le[G]_{W,\sigma+\delta},\qquad |g\circ\varphi_F^t|_{W,j,\sigma}\le|g|_{W,j,\sigma+\delta}, \tag{2.10}\]
\[ [G\circ\varphi^t_F-G]_{W,\sigma}\le C\delta^{-3}\,[F]_{W,\sigma+\delta}\ \sup_{k\in\Lambda}\langle G\rangle_{W,k,\sigma+\delta} . \tag{2.11}\]

*If \(F\) is real, \(\varphi_F^t\) maps real points to real points for \(t\in[-1,1]\).*

*Proof.* Let \(f_k=I_k^{-1}\partial_{y_k}F\), \(h_k=-I_k^{-1}\partial_{\theta_k}F\). Differentiation multiplies a coefficient \(F_\lambda\) with \(\lambda\ni k\) by \(m_k\) or \(\mathrm il_k\) and kills the others; \(\partial_{y_k}\) lowers \(m_k\) by one and may remove \(k\) from the support, but \(W_k\) is monotone. By (2.2)

\[ |f_k|_{W,k,\sigma+\delta/4},\ |h_k|_{W,k,\sigma+\delta/4}\ \le I_k^{-s}\sum_{\lambda\ni k}|\lambda|^s|F_\lambda|^sW_k(\lambda)e^{s(\sigma+\delta/4)|\lambda|}\le u_k:=\frac{16}{\delta}\langle F\rangle_{W,k,\sigma+\delta/2}. \]

Choose \(c_1\) so small that \(16c_1c_s\le s/8\); then \(c_su_k\le s\delta/8\), so Lemma 1 can be used with \(\delta/2\) in place of \(\delta\).

We look for \(a_k(t)=\sum_{n\ge1}a_k^{[n]}t^n\), \(b_k(t)=\sum_{n\ge1}b_k^{[n]}t^n\) with \(\dot a_k=f_k\circ T_t\), \(\dot b_k=h_k\circ T_t\), \(T_t=(\theta+a(t),y+b(t),\xi)\). The coefficient of \(t^n\) in \(f_k\circ T_t\) depends only on \(a^{[n']},b^{[n']}\) with \(n'\le n\); hence the coefficients are determined recursively by \(a_k^{[n+1]}=\frac1{n+1}(f_k\circ T_t)^{[n]}\), and similarly for \(b\). We claim that for every \(N\)

\[ \sum_{n\le N}|a_k^{[n]}|_{W,k,\sigma}\le u_k,\qquad\sum_{n\le N}|b_k^{[n]}|_{W,k,\sigma}\le u_k\qquad(k\in\Lambda). \]

This is trivial for \(N=0\). If it holds for \(N\), let \(T^{(N)}\) be the substitution with the truncated series \(\sum_{n\le N}\). Then \((f_k\circ T_t)^{[n]}=(f_k\circ T^{(N)})^{[n]}\) for \(n\le N\), and by (2.7) (with \(\delta/2\))

\[ \sum_{n\le N}|a_k^{[n+1]}|_{W,k,\sigma}\le|f_k\circ T^{(N)}|_{W,k,\sigma}\le\sum_\mu|(f_k)_\mu|^sW_k(\mu)e^{s(\sigma+\delta/8)|\mu|}\le|f_k|_{W,k,\sigma+\delta/4}\le u_k, \]

and the same for \(b\). This proves the claim for \(N+1\), hence for all \(N\), and (2.9) follows. By (2.1) on \(D_\sigma\) and for \(|t|\le1\) the series converge absolutely and \(|a_k|,|b_k|\le u_k^{1/s}\le u_k\le\delta/4\); hence \(T_t\) maps \(D_\sigma\) into \(D_{\sigma+\delta}\) (\(e^\sigma+\delta/4\le e^{\sigma+\delta}\)). All rearrangements are justified by absolute convergence, so \(T_t\) solves the equations (2.6) and is the flow. If \(F\) is real, so are \(a(t),b(t)\) for real \(t\) and real arguments.

(2.10) follows from (2.7). For (2.11) we use (2.8) with \(\delta/2\), then (2.5) twice and (2.2):

\[ [G\circ\varphi_F^t-G]_{W,\sigma}\le\frac{8c_s}{s\delta}\sum_\mu|G_\mu|^s\sum_{k\in\operatorname{supp}\mu}u_kW(\mu)e^{s(\sigma+\delta/4)|\mu|}=\frac{8c_s}{s\delta}\sum_ku_kW(\{k\})I_k^s\langle G\rangle_{W,k,\sigma+\delta/4} \]
\[ \le\frac{C}{\delta^2}\sup_k\langle G\rangle_{W,k,\sigma+\delta}\sum_kW(\{k\})I_k^s\langle F\rangle_{W,k,\sigma+\delta/2}=\frac C{\delta^2}\sup_k\langle G\rangle_{W,k,\sigma+\delta}\sum_\lambda\#\operatorname{supp}\lambda\,|F_\lambda|^sW(\lambda)e^{s(\sigma+\delta/2)|\lambda|}, \]

and \(\#\operatorname{supp}\lambda\le|\lambda|\le\frac8\delta e^{s\delta|\lambda|/2}\). (The term \(\lambda=0\) does not occur, since \(\operatorname{supp}0=\emptyset\).) ∎

*Remark.* The usual estimate of the Lie series \(\sum_n\frac1{n!}\mathrm{ad}_F^nG\) is useless here, because \((n!)^{-s}\) does not compensate the growth \(n!\) of \(\mathrm{ad}_F^n\). The proof of Lemma 2 replaces it by the majorant argument for power series in \(t\).

### 2.5 Changing the parameter box

Let \(\beta_*\in(0,1)\) be the absolute constant with

\[ \beta_*^se^{s}=e^{s/2}-1 . \tag{2.12}\]

**Lemma 3.** *Let \(\frac12\le\sigma\le1\). Let \(c\in[-1,1]^\Lambda\), \(\beta\in(0,1]^\Lambda\) be such that for every \(j\) either \(\beta_j=1,c_j=0\), or \(\beta_j\le\beta_*\). For \(F=F(\theta,y,\xi)\) let \(F^c(\theta,y,\xi')=F(\theta,y,c+\beta\xi')\), \((c+\beta\xi')_j=c_j+\beta_j\xi'_j\).*

*(a) \([F^c]_{W,\sigma}\le[F]_{W,\sigma}\), \(\langle F^c\rangle_{W,k,\sigma}\le\langle F\rangle_{W,k,\sigma}\) and \(|F^c|_{W,k,\sigma}\le|F|_{W,k,\sigma}\) for every weight \(W\) and every \(k\). The same holds if on both sides only the monomials with \(l\) in a given set are kept.*

*(b) For a series \(f=\sum_\alpha f_\alpha\xi^\alpha\) in \(\xi\) alone*

\[ |f^c-f(c)|_{W,k,\sigma}\le\sum_{\alpha\ne0}|f_\alpha|^sW_k(\alpha)\,|\alpha|\,e^{s\sigma|\alpha|}\max_{j\in\operatorname{supp}\alpha}\beta_j^s . \]

*Proof.* The monomial \(\xi^\alpha\) becomes \(\prod_j(c_j+\beta_j\xi_j')^{\alpha_j}\), a combination of monomials whose supports are contained in \(\operatorname{supp}\alpha\); since \(\binom\cdot\cdot^s\le\binom\cdot\cdot\), its coefficients satisfy

\[ \sum_{\alpha'}|(\cdot)_{\alpha'}|^se^{s\sigma|\alpha'|}\le\prod_jX_j^{\alpha_j},\qquad X_j=|c_j|^s+\beta_j^se^{s\sigma}. \]

If \(\beta_j=1\), \(c_j=0\), then \(X_j=e^{s\sigma}\); otherwise \(X_j\le1+\beta_*^se^s=e^{s/2}\le e^{s\sigma}\). This proves (a). In (b) \(f(c)\) is the coefficient of \(\xi'^0\) of \(f^c\); the coefficient of \(\xi'^0\) in the image of \(\xi^\alpha\) is \(c^\alpha\), and the other ones contribute at most \(\prod_jX_j^{\alpha_j}-\prod_j|c_j|^{s\alpha_j}\) (this is the sum over all terms of the expansion which contain at least one factor \(\beta_j\xi_j'\)). As \(X_j-|c_j|^s=\beta_j^se^{s\sigma}\) and \(|c_j|^s\le X_j\le e^{s\sigma}\), replacing the factors one after the other we see that the difference is at most \(\sum_j\alpha_j\beta_j^se^{s\sigma|\alpha|}\). ∎

(In the case \(\beta_j=1,c_j=0\) we use \(0^0=1\).)

### 2.6 Small divisors

**Lemma 4.** *Let \(W\) be a weight, \(\sigma\ge0\), and let \(\omega_j=\omega_j(\xi)\), \(j\in\Lambda\), be series in \(\xi\) with \(|\omega_j-\omega_j(0)|_{W,j,\sigma}\le\nu\) for all \(j\). Let \(\lambda=(l,m,\alpha)\) with \(l\ne0\) and \(2|l|\nu\le|l\cdot\omega(0)|^s\). Then \(e_\lambda/(l\cdot\omega(\xi))\) is given by a convergent series and*

\[ \Bigl[\frac{e_\lambda}{l\cdot\omega}\Bigr]_{W,\sigma}\le2\,|l\cdot\omega(0)|^{-s}\,W(\lambda)e^{s\sigma|\lambda|}. \]

*Proof.* \(l\cdot\omega(\xi)=l\cdot\omega(0)(1+X)\) with \(X=\sum_jl_j(\omega_j-\omega_j(0))/(l\cdot\omega(0))\), and \(1/(1+X)=\sum_{q\ge0}(-X)^q\). Expanding \(X^q\) into products of monomials of \(\omega_j-\omega_j(0)\), \(j\in\operatorname{supp}l\subset\operatorname{supp}\lambda\), and using (2.3) with \(k=j\) for every factor, we get \([e_\lambda X^q]_{W,\sigma}\le W(\lambda)e^{s\sigma|\lambda|}\bigl(\sum_j|l_j|^s\nu\,|l\cdot\omega(0)|^{-s}\bigr)^q\le W(\lambda)e^{s\sigma|\lambda|}2^{-q}\), because \(\sum_j|l_j|^s\le|l|\). Sum over \(q\). ∎

**Lemma 5.** *Let \(B=\prod_{j\in\Lambda}[c_j-b_j,c_j+b_j]\) and let \(\omega:B\to\mathbb R^\Lambda\) be \(C^1\) with \(\sum_j|\partial_{v_k}(\omega_j(v)-v_j)|\le\frac12\) for all \(k\in\Lambda\), \(v\in B\). Let \(l\in\mathbb Z^\Lambda\setminus\{0\}\) and let \(k\) be such that \(|l_k|=\max_j|l_j|\). If \(v\) is uniformly distributed in \(B\) then for all \(\chi>0\)*

\[ \mathbb P\bigl(|l\cdot\omega(v)|\le\chi\bigr)\le\frac{2\chi}{b_k}. \]

*Proof.* Fix \(v_j\), \(j\ne k\). Then \(|\partial_{v_k}(l\cdot\omega)-l_k|\le\sum_j|l_j||\partial_{v_k}(\omega_j-v_j)|\le\frac12|l_k|\). Hence \(l\cdot\omega\) is a strictly monotone function of \(v_k\) whose derivative has modulus at least \(\frac12|l_k|\ge\frac12\), and the set of \(v_k\) with \(|l\cdot\omega|\le\chi\) is an interval of length at most \(4\chi\). Divide by \(2b_k\). ∎

## 3. An abstract KAM theorem in \(\ell^s\)-quasi-norms

### 3.1 The numbers of the iteration

Let \(m_0\in\mathbb N\), \(m_{n+1}=\lceil\frac54m_n\rceil\) for \(n\ge0\), and

\[ \chi_n=2^{-0.99\,m_n},\quad K_n=2^{m_n/2000},\quad\rho_n=2^{-5(m_{n+1}-m_n)},\quad\delta_n=2^{-n-5},\quad\sigma_n=\tfrac12+2^{-n-1}. \]

\(\chi_n\) will be the lower bound for the divisors, \(K_n\) the cut-off for \(|l|\), \(\rho_n\) the factor by which the \(y\)-domain shrinks. We have \(\frac54m_n\le m_{n+1}\le\frac54m_n+1\), hence

\[ m_n-m_0\ge\tfrac n4m_0,\qquad\sum_{k<n}m_k\ge4(m_n-m_0)-4n. \tag{3.1}\]

By the first inequality, for given absolute constants \(C,a>0\) there is \(m_*\) such that

\[ C\,2^{10n}\le2^{a\,m_n}\quad\text{for all }n\ge0\text{ if }m_0\ge m_* . \tag{3.2}\]

This will be used finitely often, with absolute constants \(C\) and \(a\ge10^{-4}\); "\(m_0\) large" means \(m_0\ge m_*\) with a suitable absolute constant \(m_*\).

### 3.2 Boxes and weights

Let \(\tau_j\in\{2^{-1},2^{-2},\dots\}\), \(\tau_j\le2^{-m_0}\) (\(j\in\Lambda\)). \(\tau_j\) is the strength of the randomness at \(j\). For \(n\ge0\) let

\[ b_{n,j}=\begin{cases}2^{-m_n}&\text{if }2^{-m_n}\le\beta_*\tau_j,\\ \tau_j&\text{otherwise,}\end{cases}\qquad g_{n,j}=\max\bigl(1,2^{-m_n}/\tau_j\bigr),\qquad g_n(A)=\max_{j\in A}g_{n,j}\quad(\emptyset\ne A\subset\Lambda). \]

(\(\beta_*\) is from (2.12); note \(b_{0,j}=\tau_j\).) Let \(W_n\) be the weight generated by \(p_j=I_j^{-s}\) and \(q_j=g_{n,j}\), with relative weights \(W_{n,k}\), and let \(W^I\) be the weight generated by \(p_j=I_j^{-s}\), \(q_j=1\); thus \(W^I_k(A)=\max_{j\in A\cup\{k\}}(I_k/I_j)^s\). For \(m_0\) large the following holds.

* (3.3) \(b_{n,j}\le\beta_*^{-1}2^{-m_n}\) and \(b_{n,j}^{-1}\le2^{m_n}g_{n,j}\). For \(k\le n\) the quotient \(b_{n,j}/b_{k,j}\) is a power \(2^{-i}\), \(i\ge0\), and is either \(1\) or \(\le\beta_*\).
* (3.4) \(W_n(\{k\})\ge I_k^{-s}\); \(W_{n+1}\le W_n\); \(W^I_k\le W_{n+1,k}\le W_{n,k}\).
* (3.5) \(g_{n+1}(A)\min\{1,4\cdot2^{m_n}\chi_{n+1}\,g_n(A)\}\le4\cdot2^{m_n}\chi_{n+1}\,g_n(A)\).
* (3.6) If \(k\le n\) and \(i\in A\), then \(g_{n+1}(A)\,(b_{n+1,i}/b_{k,i})^s\le\beta_*^{-s}2^{s(m_k-m_{n+1})}g_k(A)\).

*Proof.* (3.3): If \(b_{n,j}=\tau_j\) then \(\beta_*\tau_j<2^{-m_n}\), and \(\tau_j^{-1}=2^{m_n}2^{-m_n}/\tau_j\). If \(b_{k,j}=2^{-m_k}\) and \(k<n\), then \(b_{n,j}=2^{-m_n}\) and the quotient is \(2^{m_k-m_n}\le2^{-m_0/4}\le\beta_*\) for \(m_0\) large. If \(b_{k,j}=\tau_j\), the quotient is \(1\) or \(2^{-m_n}/\tau_j\le\beta_*\). (3.4): \(g_{n,j}\ge1\) is nonincreasing in \(n\). For \(\tau_j\ge\tau_k\) we have \(g_{n,j}/g_{n,k}\le1\). For \(\tau_j<\tau_k\) the function \(x\mapsto\max(1,x/\tau_j)/\max(1,x/\tau_k)\) is \(\ge1\) and nondecreasing in \(x>0\). Hence \(\max(1,g_{n,j}/g_{n,k})\) is nonincreasing in \(n\), and \(W_{n,k}(A)=W^I_k(A)\max_{j\in A\cup\{k\}}\max(1,g_{n,j}/g_{n,k})\). (3.5): Let \(\tau=\min_A\tau_j\), so that \(g_n(A)=\max(1,2^{-m_n}/\tau)\). If \(\tau\ge2^{-m_{n+1}}\) then \(g_{n+1}(A)=1\). Otherwise \(g_{n+1}(A)=2^{-m_{n+1}}/\tau=2^{m_n-m_{n+1}}g_n(A)\) and \(2^{-m_{n+1}}\le\chi_{n+1}\). (3.6): If \(\tau\ge2^{-m_{n+1}}\) then \(g_{n+1}(A)=1\) and by (3.3) \(b_{n+1,i}/b_{k,i}\le\beta_*^{-1}2^{-m_{n+1}}2^{m_k}g_{k,i}\); use \(g_{k,i}^s\le g_k(A)\). Otherwise \(g_{n+1}(A)=2^{m_k-m_{n+1}}g_k(A)\le2^{s(m_k-m_{n+1})}g_k(A)\) and the quotient is \(\le1\). ∎

Let \(v^0\in\mathbb R^\Lambda\), \(B_0=\prod_j[v_j^0-\tau_j,v_j^0+\tau_j]\), and let \(v\) be uniformly distributed in \(B_0\); \(\mathbb P,\mathbb E\) refer to this distribution. For each \(j\) divide \([v_j^0-\tau_j,v_j^0+\tau_j]\) into intervals of length \(2b_{n,j}\). The products of these intervals are the *boxes of generation \(n\)*. By (3.3) the boxes of generation \(n+1\) refine those of generation \(n\); there is one box of generation \(0\). For almost every \(v\) let \(B_n(v)\) be the box of generation \(n\) containing \(v\), \(c_n(v)\) its centre, and \(\xi^{(n)}=\xi^{(n)}(v)\in[-1,1]^\Lambda\) the coordinates in it: \(v_j=c_{n,j}+b_{n,j}\xi^{(n)}_j\). If \(k\le n\) then \(\xi^{(k)}=c+\beta\xi^{(n)}\) with \(\beta_j=b_{n,j}/b_{k,j}\) and with \(c,\beta\) as in Lemma 3. Let \(\mathfrak F_n\) be the finite \(\sigma\)-algebra generated by the boxes of generation \(n\); given \(\mathfrak F_n\), \(v\) is uniformly distributed in \(B_n(v)\).

### 3.3 The theorem

For functions \(f(\theta)=\sum_lf_le^{\mathrm il\cdot\theta}\) on \(\mathbb T^\Lambda\) let \(|f|_{k,\sigma}=\sum_l|f_l|^sW_k^I(l)e^{s\sigma|l|}\).

**Theorem 3.** *There is an absolute constant \(m_*\) with the following property. Let \(\Lambda\) be finite, \(0<I_j\le1\), \(m_0\ge m_*\), \(\tau_j\in2^{-\mathbb N}\), \(\tau_j\le2^{-m_0}\) \((j\in\Lambda)\), let \(v\) be uniformly distributed in \(B_0\) and \(\xi=\xi^{(0)}(v)\), i.e. \(v_j=v_j^0+\tau_j\xi_j\). Let*

\[ H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(\xi)I_jy_j+R_0(\theta,y,\xi)+Q_0(\theta,y,\xi),\qquad\omega_j^{(0)}=v_j+\zeta_j(\xi), \]

*be real, \(R_0\) of degree \(\le1\) in \(y\) and without monomials \(\xi^\alpha\), \(Q_0\) with all monomials of degree \(\ge2\) in \(y\), and assume*

* *(H1) \(\displaystyle\sum_{\alpha\ne0}|\zeta_{j,\alpha}|^s\,W_{0,j}(\alpha)\max_{k\in\operatorname{supp}\alpha}\tau_k^{-s}\,e^{s|\alpha|}\le1\) for all \(j\), and \(\displaystyle\sum_{j}\sum_{\alpha\ni k}\alpha_k|\zeta_{j,\alpha}|\le\tfrac14\tau_k\) for all \(k\);*
* *(H2) \([R_0]_{W_0,1}\le2^{-m_0/2}\);*
* *(H3) \(\sup_k\langle Q_0\rangle_{W_0,k,1}\le2^{-0.4m_0}\).*

*Then there is a Borel set \(G\subset B_0\), \(\mathbb P(G)\ge1-2^{-0.07m_0}\), such that for every \(v\in G\) there are \(\omega=\omega(v)\in\mathbb R^\Lambda\) and real analytic \(A,B:\mathbb T^\Lambda\to\mathbb R^\Lambda\), such that with \(\mathbf K(\theta)=(\theta+A(\theta),B(\theta))\):*

*(a) for every \(\theta\in\mathbb T^\Lambda\), \(t\mapsto\mathbf K(\theta+t\omega)\), \(t\in\mathbb R\), is a solution of the Hamiltonian equations (2.6) of \(H_0\) at the parameter value \(v\);*

*(b) \(|A_k|_{k,1/2}\le2^{-0.2m_0}\) and \(|B_k|_{k,1/2}\le2^{-0.2m_0}\) for all \(k\);*

*(c) \(|\omega_j-v_j-\zeta_j|\le3\cdot2^{-5m_0}\) for all \(j\);*

*(d) if \(l\in\mathbb Z^\Lambda\setminus\{0\}\) and \(n\ge0\) are such that \(|l|\le2^{m_n}\) and \(2^{-m_n}\le\min_{j\in\operatorname{supp}l}\tau_j\), then \(\mathbb P\bigl(v\in G,\ |l\cdot\omega(v)|\le2^{-2m_n}\bigr)\le4\cdot2^{-m_n}\).*

No structure of \(\Lambda\) enters, and all constants are independent of \(\Lambda\), \(I\) and \(\tau\). Note that \(R_0\) is measured in a global \(\ell^s\)-quasi-norm (a sum over all of \(\Lambda\)) with the weight \(\max_j I_j^{-s}\cdot\max_j(2^{-m_0}/\tau_j)\), while \(Q_0\), which contains the twist, is measured only locally.

## 4. Proof of Theorem 3

### 4.1 The inductive construction

Put \(G_{-1}=B_0\). For \(n=0,1,2,\dots\) we construct, for every box \(B_n\) of generation \(n\) contained in \(G_{n-1}\), a real Hamiltonian

\[ H_n=N_n+R_n+Q_n,\qquad N_n=\sum_j\omega_j^{(n)}I_jy_j , \]

a series in \(\theta,y\) and \(\xi^{(n)}\), where \(R_n\) has degree \(\le1\) in \(y\) and contains no monomial depending on \(\xi^{(n)}\) only, and \(Q_n\) contains only monomials of degree \(\ge2\) in \(y\). The frequencies have the form

\[ \omega_j^{(n)}=v_j+\zeta_j+\sum_{k<n}\eta_j^{(k)},\qquad\eta_j^{(k)}=\sum_\alpha\eta_{j,\alpha}^{(k)}(\xi^{(k)})^\alpha,\qquad\eta^{(k)}_{j,\alpha}=I_j^{-1}(R_k)_{(0,\mathbf e_j,\alpha)}, \tag{4.1}\]

\(\mathbf e_j\) the unit vector; functions of \(\xi^{(k)}\) are regarded as functions of \(v\), or of \(\xi^{(n)}\) for \(n\ge k\) by the substitution of Lemma 3. Put

\[ r_n=[R_n]_{W_n,\sigma_n},\qquad q_n=\sup_{k}\langle Q_n\rangle_{W_n,k,\sigma_n},\qquad G_n=\{v\in G_{n-1}:\ r_n\le2^{-0.4m_n},\ q_n\le2^{-0.4m_n}\}. \]

\(r_n,q_n\) are constant on the boxes of generation \(n\), so \(G_n\) is a union of such boxes. For \(n=0\) the Hamiltonian is given, \(\sigma_0=1\), and \(G_0=B_0\) by (H2), (H3).

If \(v\) runs through a box \(B_n\subset G_{n-1}\), then \(r_k\le2^{-0.4m_k}\) for all \(k<n\). This is all that is needed for the following lemma.

**Lemma 6.** *Let \(m_0\) be large, \(n\ge0\), \(B_n\subset G_{n-1}\), \(B_{n+1}\subset B_n\) boxes of generations \(n\), \(n+1\), \(c_{n+1}\) the centre of \(B_{n+1}\).*

*(a) As series in \(\xi^{(n+1)}\), \(\bigl|\omega_j^{(n)}-\omega_j^{(n)}(c_{n+1})\bigr|_{W_{n+1},j,\sigma_n-\delta_n}\le\nu_n:=C2^n2^{-sm_{n+1}}\) for all \(j\).*

*(b) \(\sum_j|\partial_{v_k}(\omega_j^{(n)}(v)-v_j)|\le\frac12\) for all \(k\in\Lambda\), \(v\in B_n\).*

*(c) \(|\eta_j^{(k)}(v)|\le r_k^{1/s}\le2^{-4m_k}\) for \(k<n\), \(v\in B_n\).*

*Proof.* (a) Let \(\sigma=\sigma_n-\delta_n\in[\frac12,1]\). The three parts of (4.1) are treated separately. First, \(v_j-c_{n+1,j}=b_{n+1,j}\xi_j^{(n+1)}\) has the quasi-norm \(b_{n+1,j}^se^{s\sigma}\le C2^{-sm_{n+1}}\) by (3.3). Secondly, by Lemma 3(b) with \(\beta_i=b_{n+1,i}/\tau_i\le\beta_*^{-1}2^{-m_{n+1}}\tau_i^{-1}\), by \(W_{n+1,j}\le W_{0,j}\) and \(|\alpha|e^{s\sigma|\alpha|}\le\frac4{\delta_n}e^{s|\alpha|}\), the function \(\zeta_j-\zeta_j(c_{n+1})\) has quasi-norm at most \(\frac4{\delta_n}\beta_*^{-s}2^{-sm_{n+1}}\) times the first sum in (H1). Thirdly, let \(k<n\). For \(\alpha\ne0\) let \(A=\operatorname{supp}\alpha\cup\{j\}\). Since \(W_{n+1,j}(\alpha)\le W_j^I(\alpha)g_{n+1}(A)\), (3.6) gives

\[ W_{n+1,j}(\alpha)\max_{i\in\operatorname{supp}\alpha}(b_{n+1,i}/b_{k,i})^s\le\beta_*^{-s}2^{s(m_k-m_{n+1})}W_j^I(\alpha)g_k(A)=\beta_*^{-s}2^{s(m_k-m_{n+1})}I_j^sW_k\bigl((0,\mathbf e_j,\alpha)\bigr). \]

Here \(W_k(\cdot)\) is the weight of generation \(k\). As \(I_j^s|\eta_{j,\alpha}^{(k)}|^s=|(R_k)_{(0,\mathbf e_j,\alpha)}|^s\) and \(|\alpha|e^{s\sigma|\alpha|}\le\frac4{\delta_n}e^{s\sigma_k|\alpha|}\), Lemma 3(b) shows that \(\eta_j^{(k)}-\eta_j^{(k)}(c_{n+1})\) has quasi-norm at most \(\frac4{\delta_n}\beta_*^{-s}2^{-sm_{n+1}}2^{sm_k}r_k\le\frac{C}{\delta_n}2^{-sm_{n+1}}2^{-0.3m_k}\). Sum over \(k<n\).

(b) For \(v\in B_n\), \(\sum_j|\partial_{v_k}\zeta_j|\le\tau_k^{-1}\sum_j\sum_{\alpha\ni k}\alpha_k|\zeta_{j,\alpha}|\le\frac14\) by (H1). For \(i<n\) we have, because \(\alpha_k^s\le e^{s\sigma_i|\alpha|}\) (as \(xe^{-x/2}\le1\)) and \(W_i((0,\mathbf e_j,\alpha))\ge I_j^{-s}g_{i,k}\) for \(\alpha\ni k\),

\[ \sum_j\sum_{\alpha\ni k}\alpha_k|\eta_{j,\alpha}^{(i)}|\le\Bigl(\sum_j\sum_{\alpha\ni k}\alpha_k^sI_j^{-s}|(R_i)_{(0,\mathbf e_j,\alpha)}|^s\Bigr)^{1/s}\le\Bigl(\frac{r_i}{g_{i,k}}\Bigr)^{1/s}, \]

hence, with \(1/s=10\) and (3.3), \(\sum_j|\partial_{v_k}\eta_j^{(i)}|\le b_{i,k}^{-1}(r_i/g_{i,k})^{10}\le2^{m_i}g_{i,k}^{-9}r_i^{10}\le2^{-3m_i}\). The sum over \(i\) is at most \(\frac14\).

(c) \(|\eta^{(k)}_j(v)|\le\sum_\alpha|\eta_{j,\alpha}^{(k)}|\le\bigl(\sum_\alpha I_j^{-s}|(R_k)_{(0,\mathbf e_j,\alpha)}|^s\bigr)^{1/s}\le r_k^{1/s}\). ∎

### 4.2 One step

Let \(B_n\subset G_n\) and let \(B_{n+1}\subset B_n\) be a box of generation \(n+1\). We express \(H_n\) in the variables \(\xi=\xi^{(n+1)}\) of \(B_{n+1}\) and denote the result by \(H_n^c=N_n+R_n^c+Q_n^c\). Put \(W=W_{n+1}\). By Lemma 3(a) and (3.4)

\[ [R_n^c]_{W,\sigma_n}\le r_n,\qquad\langle Q_n^c\rangle_{W,k,\sigma_n}\le q_n,\qquad r_n,q_n\le2^{-0.4m_n}. \tag{4.2}\]

*Decision.* Let \(\mathcal B=\mathcal B(B_{n+1})\) be the set of all \(l\in\mathbb Z^\Lambda\setminus\{0\}\) with \(|l|>K_{n+1}\) or \(|l\cdot\omega^{(n)}(c_{n+1})|<\chi_{n+1}\). Decompose \(R_n^c=Z+X+Y\), where \(Z\) consists of the monomials with \(l=0\), \(X\) of those with \(l\in\mathcal B\), and \(Y\) of the others. \(Z,X,Y\) are real because \(\mathcal B=-\mathcal B\). The terms \(X\) are postponed.

*Transformation.* By Lemma 6(a) and (3.2)

\[ 2K_{n+1}\nu_n=2C2^n2^{(0.0005-0.1)m_{n+1}}\le2^{-0.099m_{n+1}}=\chi_{n+1}^s. \tag{4.3}\]

Hence Lemma 4 applies with \(\nu=\nu_n\), \(\sigma=\sigma_n-\delta_n\) to all monomials \(e_\lambda\) of \(Y\), and the real series \(F=F_n=\sum_\lambda Y_\lambda e_\lambda/(\mathrm il\cdot\omega^{(n)}(\xi))\) satisfies

\[ \sum_j\omega_j^{(n)}\partial_{\theta_j}F=Y,\qquad[F]_{W,\sigma_n-\delta_n}\le2\chi_{n+1}^{-s}r_n\le2^{-0.27m_n}, \tag{4.4}\]

since \(\chi_{n+1}^{-s}=2^{0.099m_{n+1}}\le2^{0.12375m_n+0.1}\). By (3.4), (2.5) and (3.2) \(\sup_k\langle F\rangle_{W,k,\sigma_n-\delta_n}\le[F]_{W,\sigma_n-\delta_n}\le c_1\delta_n^2\), so Lemma 2 applies with \(\sigma=\sigma_n-2\delta_n\), \(\delta=\delta_n\). Let \(\varphi=\varphi_F^1\). Since \(\{N_n,F\}=-\sum_j\omega_j^{(n)}\partial_{\theta_j}F=-Y\),

\[ N_n\circ\varphi=N_n-\int_0^1Y\circ\varphi_F^t\,dt, \]
\[ H_n^c\circ\varphi=N_n+Z+X+Q_n^c+E,\qquad E=\bigl[(R_n^c+Q_n^c)\circ\varphi-(R_n^c+Q_n^c)\bigr]-\int_0^1\bigl(Y\circ\varphi_F^t-Y\bigr)dt . \]

By (2.11), (4.2), (4.4), (2.5) and (3.2)

\[ [E]_{W,\sigma_n-2\delta_n}\le C\delta_n^{-3}\,\chi_{n+1}^{-s}r_n\,(2r_n+q_n)\le2^{-0.27m_n}r_n . \tag{4.5}\]

*Rescaling.* For \(0<\rho\le1\) let \((S_\rho f)(\theta,y,\xi)=\rho^{-1}f(\theta,\rho y,\xi)\). A monomial of degree \(q\) in \(y\) is multiplied by \(\rho^{q-1}\). If \((\theta(t),\rho y(t))\) solves the equations (2.6) of a Hamiltonian \(H\), then \((\theta(t),y(t))\) solves those of \(S_\rho H\), and conversely. We define \(H_{n+1}\) as \(S_{\rho_n}(H_n^c\circ\varphi)\) without the monomials which depend on \(\xi\) only (they do not influence the equations of motion). The part \(Z=\sum_j\eta_j^{(n)}I_jy_j\) is added to \(N_n\); this gives (4.1) for \(n+1\). Let \(E=E'+E''\), \(E'\) of degree \(\le1\) and \(E''\) of degree \(\ge2\) in \(y\). Then \(R_{n+1}=S_{\rho_n}(X+E')\) (without the monomials in \(\xi\) only) and \(Q_{n+1}=S_{\rho_n}(Q_n^c+E'')\), and as \(\sigma_{n+1}\le\sigma_n-2\delta_n\)

\[ r_{n+1}\le\rho_n^{-s}\bigl([X]_{W_{n+1},\sigma_{n+1}}+2^{-0.27m_n}r_n\bigr),\qquad q_{n+1}\le\rho_n^s\bigl(q_n+2^{-0.27m_n}r_n\bigr). \tag{4.6}\]

Since \(\rho_n^s=2^{-(m_{n+1}-m_n)/2}\) and \(m_{n+1}-m_n\ge m_0/4\), the second inequality gives

\[ q_{n+1}\le2\cdot2^{-0.4m_n}2^{-0.5(m_{n+1}-m_n)}=2\cdot2^{-0.1(m_{n+1}-m_n)}2^{-0.4m_{n+1}}\le2^{-0.4m_{n+1}} . \tag{4.7}\]

### 4.3 The postponed terms

Write \(X=X_1+X_2\), \(X_2\) the part with \(|l|>K_{n+1}\). Clearly \([X_2]_{W_{n+1},\sigma_{n+1}}\le e^{-s\delta_nK_{n+1}}[R_n^c]_{W_{n+1},\sigma_n}\le2^{-0.27m_n}r_n\) (by (3.2) \(s\delta_nK_{n+1}\ge m_n\)). To \(X_1\) belong the \(l\ne0\) with \(|l|\le K_{n+1}\) and \(|l\cdot\omega^{(n)}(c_{n+1})|<\chi_{n+1}\). For such \(l\) and all \(v\in B_{n+1}\) Lemma 6(a), (2.1) and (4.3) give

\[ |l\cdot\omega^{(n)}(v)-l\cdot\omega^{(n)}(c_{n+1})|\le K_{n+1}\nu_n^{1/s}\le(K_{n+1}\nu_n)^{1/s}\le\chi_{n+1},\qquad\text{so }|l\cdot\omega^{(n)}(v)|<2\chi_{n+1}. \]

Therefore, on a box \(B_n\subset G_n\), Lemma 5 (with Lemma 6(b)) and (3.3) show, \(k\in\operatorname{supp}l\) being an index with \(|l_k|=\max|l_j|\),

\[ \mathbb P\bigl(l\in\mathcal B(B_{n+1}(v))\mid\mathfrak F_n\bigr)\le\mathbb P\bigl(|l\cdot\omega^{(n)}(v)|<2\chi_{n+1}\mid\mathfrak F_n\bigr)\le\frac{4\chi_{n+1}}{b_{n,k}}\le4\cdot2^{m_n}\chi_{n+1}g_{n,k}\qquad(0<|l|\le K_{n+1}). \tag{4.8}\]

The coefficients of \(R_n\) (as a series in \(\xi^{(n)}\)) are \(\mathfrak F_n\)-measurable, and by Lemma 3(a), applied to the monomials with \(l\in\mathcal B\), \(0<|l|\le K_{n+1}\),

\[ [X_1]_{W_{n+1},\sigma_n}\le\sum_{\lambda:\,0<|l|\le K_{n+1}}\mathbf 1_{\{l\in\mathcal B(B_{n+1}(v))\}}\,|(R_n)_\lambda|^s\,W_{n+1}(\lambda)\,e^{s\sigma_n|\lambda|}. \]

We take the conditional expectation. For each \(\lambda\), by (4.8) with \(g_{n,k}\le g_n(\operatorname{supp}\lambda)\), and by (3.5),

\[ W_{n+1}(\lambda)\,\mathbb P(l\in\mathcal B\mid\mathfrak F_n)\le\max_{j\in\operatorname{supp}\lambda}I_j^{-s}\ g_{n+1}(\operatorname{supp}\lambda)\min\{1,4\cdot2^{m_n}\chi_{n+1}g_n(\operatorname{supp}\lambda)\}\le4\cdot2^{m_n}\chi_{n+1}W_n(\lambda). \]

Hence on \(G_n\)

\[ \mathbb E\bigl([X_1]_{W_{n+1},\sigma_n}\mid\mathfrak F_n\bigr)\le4\cdot2^{m_n}\chi_{n+1}\,r_n\le4\cdot2^{-0.2375m_n}r_n , \tag{4.9}\]

because \(0.99\,m_{n+1}\ge1.2375\,m_n\). *This is the main point of the proof: the sum over all \(l\) is taken in the quasi-norm, and each single \(l\) needs only the trivial estimate (4.8) of one probability.*

### 4.4 The measure of the good set

By (4.6), (4.9) and \(\rho_n^{-s}=2^{(m_{n+1}-m_n)/2}\le2^{0.125m_n+0.5}\), on \(G_n\)

\[ \mathbb E(r_{n+1}\mid\mathfrak F_n)\le2^{0.125m_n+0.5}\bigl(4\cdot2^{-0.2375m_n}+2\cdot2^{-0.27m_n}\bigr)r_n\le2^{-0.11m_n}r_n . \]

Multiplying with \(\mathbf 1_{G_n}\le\mathbf 1_{G_{n-1}}\) and taking expectations, \(\mathbb E(r_{n+1}\mathbf 1_{G_n})\le2^{-0.11m_n}\mathbb E(r_n\mathbf 1_{G_{n-1}})\) for all \(n\ge0\). With (3.1) and (H2)

\[ \mathbb E(r_n\mathbf 1_{G_{n-1}})\le2^{-0.11\sum_{k<n}m_k}r_0\le2^{-0.44(m_n-m_0)+0.44n}2^{-0.5m_0}\le2^{-0.43(m_n-m_0)-0.5m_0}=2^{-0.43m_n-0.07m_0} \]

(for \(m_0\ge176\), as \(m_n-m_0\ge nm_0/4\)). By (4.7) \(G_{n-1}\setminus G_n=\{v\in G_{n-1}:r_n>2^{-0.4m_n}\}\) for \(n\ge1\), so by Markov's inequality \(\mathbb P(G_{n-1}\setminus G_n)\le2^{-0.03m_n-0.07m_0}\). Let \(G\) be the intersection of all \(G_n\), without the points on the boundaries of boxes. Then \(\mathbb P(B_0\setminus G)\le2^{-0.07m_0}\sum_{n\ge1}2^{-0.03m_n}\le2^{-0.07m_0}\).

### 4.5 The torus

Let \(v\in G\). We insert the values \(\xi^{(n)}(v)\in[-1,1]^\Lambda\) of the parameters everywhere. For functions \(f(\theta,y)=\sum_{l,m}f_{l,m}e^{\mathrm il\cdot\theta}y^m\) let \(|f|_{k,\sigma}=\sum_{l,m}|f_{l,m}|^sW^I_k(\operatorname{supp}l\cup\operatorname{supp}m)e^{s\sigma(|l|+|m|)}\). If \(f\) arises from a series \(\tilde f\) in \((\theta,y,\xi)\) by inserting a point \(\xi\in[-1,1]^\Lambda\), then \(|f|_{k,\sigma}\le|\tilde f|_{W_n,k,\sigma}\) for every \(n\), by (3.4). Lemma 1 applies to such functions and the weight \(W^I\) (there are just no parameters).

*Convergence.* Let \(\Phi_n=\varphi_{F_n}^1:(\theta,y)\mapsto(\theta+a^{(n)},y+b^{(n)})\). By (2.9), (4.4) and (3.2)

\[ |a_k^{(n)}|_{k,\sigma_{n+1}},\ |b_k^{(n)}|_{k,\sigma_{n+1}}\le C\delta_n^{-1}2^{-0.27m_n}\le f_n:=2^{-0.25m_n}. \]

Let \(\mathcal S_n(\theta,y)=(\theta,\rho_ny)\), \(\Psi_0=\mathrm{id}\), \(\Psi_{n+1}=\Psi_n\circ\Phi_n\circ\mathcal S_n\). With \(D'_\sigma=\{|\mathrm{Im}\,\theta_j|\le\sigma,|y_j|\le e^\sigma\}\) we have \(\Phi_n\mathcal S_n(D'_{\sigma_{n+1}})\subset\Phi_n(D'_{\sigma_{n+1}})\subset D'_{\sigma_n}\) by Lemma 2; so \(\Psi_n\) is defined on \(D'_{\sigma_n}\). By Section 4.2 \(\Psi_n\) maps solutions of the equations of \(H_n\) to solutions of the equations of \(H_0\). Write \(\Psi_n(\theta,y)=(\theta+A^{(n)},P_ny+B^{(n)})\), \(P_n=\prod_{i<n}\rho_i\). Then

\[ A^{(n+1)}=(a^{(n)}+A^{(n)}\circ\Phi_n)\circ\mathcal S_n,\qquad B^{(n+1)}=(P_nb^{(n)}+B^{(n)}\circ\Phi_n)\circ\mathcal S_n. \]

Composition with \(\mathcal S_n\) does not increase \(|\cdot|_{k,\sigma}\), and \(|g\circ\Phi_n|_{k,\sigma_{n+1}}\le|g|_{k,\sigma_n}\) by (2.7) (\(c_sf_n\le s\delta_n/4\)). By induction

\[ |A_k^{(n)}|_{k,\sigma_n},\ |B_k^{(n)}|_{k,\sigma_n}\le\sum_{i<n}f_i\le2^{-0.2m_0}. \tag{4.10}\]

Let \(\mathbf K_n(\theta)=\Psi_n(\theta,0)\). As \(\mathcal S_n(\theta,0)=(\theta,0)\), the recursion at \(y=0\) gives \(A^{(n+1)}(\theta,0)-A^{(n)}(\theta,0)=a^{(n)}(\theta,0)+(A^{(n)}\circ\Phi_n-A^{(n)})(\theta,0)\), and similarly for \(B\); by (2.8), (2.2) and (4.10) the \(|\cdot|_{k,\sigma_{n+1}}\)-quasi-norms of these differences are \(\le f_n+C\delta_n^{-2}f_n\), which is summable. Hence \(\mathbf K_n\to\mathbf K=(\theta+A,B)\) uniformly on \(\{|\mathrm{Im}\,\theta_j|\le\frac12\}\), and (b) holds.

*Dynamics.* By Lemma 6(c) \(\omega^{(n)}(v)\) converges to some \(\omega\), and

\[ |\omega_j-\omega_j^{(n)}(v)|\le\sum_{k\ge n}r_k^{10}\le2\cdot2^{-4m_n}\quad(n\ge0). \tag{4.11}\]

Moreover \(|\omega_j-v_j-\zeta_j|\le r_0^{10}+\sum_{k\ge1}2^{-4m_k}\le2^{-5m_0}+2\cdot2^{-4m_1}\le3\cdot2^{-5m_0}\), which is (c). For real \(\theta\) and \(|y|_\infty\le1\) we have for the functions at the parameter \(v\), using \(|\lambda|^s\le e^{s\sigma_n|\lambda|}\), (2.1) and (2.5),

\[ |I_j^{-1}\partial_{y_j}R_n|,\ |I_j^{-1}\partial_{\theta_j}R_n|\le\langle R_n\rangle_{W_n,j,\sigma_n}^{1/s}\le r_n^{10},\qquad|I_j^{-1}\partial_{y_j}Q_n|\le q_n^{10}|y|_\infty,\quad|I_j^{-1}\partial_{\theta_j}Q_n|\le q_n^{10}|y|_\infty^2 . \]

Let \(\theta^0\in\mathbb T^\Lambda\), \(T>0\), and let \((\theta_n(t),y_n(t))\) be the solution of the equations of \(H_n\) with initial value \((\theta^0,0)\). As long as \(|y_n|_\infty\le1\) we have \(|\dot y_n|_\infty\le r_n^{10}+|y_n|_\infty^2\) and \(|\dot\theta_n-\omega^{(n)}|_\infty\le r_n^{10}+|y_n|_\infty\). If \(n\) is so large that \(4T^2r_n^{10}<1\) and \(2Tr_n^{10}<1\), it follows that \(|y_n(t)|_\infty\le2Tr_n^{10}\) for \(|t|\le T\) (as long as this holds, \(|y_n(t)|_\infty\le T(r_n^{10}+4T^2r_n^{20})<2Tr_n^{10}\)). So \(y_n(t)\to0\) and \(\theta_n(t)-\theta^0-t\omega^{(n)}\to0\) uniformly on \([-T,T]\). By (4.10) and (2.1) the maps \(\Psi_n\) are Lipschitz on real \(\theta\), \(|y|_\infty\le1\) with a constant independent of \(n\); hence \(\Psi_n(\theta_n(t),y_n(t))-\mathbf K_n(\theta^0+t\omega^{(n)})\to0\) and \(\Psi_n(\theta_n(t),y_n(t))\to\mathbf K(\theta^0+t\omega)\), uniformly on \([-T,T]\). The left hand sides are solutions of the equations of \(H_0\); so is the limit. This proves (a).

*Divisors of the final frequencies.* Let \(l\) and \(n\) be as in (d). If \(v\in G\) and \(|l\cdot\omega(v)|\le2^{-2m_n}\) then by (4.11) \(|l\cdot\omega^{(n)}(v)|\le2^{-2m_n}+2|l|2^{-4m_n}\le2\cdot2^{-2m_n}\). Since \(G\subset G_n\), Lemma 5 on the boxes \(B_n\subset G_n\), (3.3) and \(g_{n,k}=1\) for \(k\in\operatorname{supp}l\) show that the probability of this event is at most \(4\cdot2^{-2m_n}\cdot2^{m_n}\). This is (d), and Theorem 3 is proved. ∎

## 5. The lattice in a finite volume

### 5.1 Coordinates

Let \(d,r,R,D,C_0,\vartheta\) be as in Theorem 1, \(\kappa:=1-\vartheta\in(0,\frac12]\), and let \(P\in\mathcal P\), \(I\) with (1.2) and \(0<\varepsilon\le1\) be given. In Sections 5 and 6 \(C\) denotes constants which depend only on \(d,r,R,D,C_0,\vartheta\). "\(\varepsilon\) small" means \(\varepsilon\le\varepsilon_0\) with \(\varepsilon_0>0\) depending only on these numbers. Put

\[ \varepsilon_j=\varepsilon I_j^r\le\varepsilon,\qquad\text{so that}\qquad\sum_{j\in J}\varepsilon_j^{\vartheta}\le C_0\varepsilon^\vartheta,\qquad \frac{I_j}{I_k}\le C_0^{|j-k|},\quad\frac{\varepsilon_j}{\varepsilon_k}\le C_0^{r|j-k|}\quad(j,k\in J). \tag{5.1}\]

Let \(\Lambda=\Lambda_N=\{j\in J:|j|\le N\}\), \(P^{(N)}=\sum_{x:B(x,R)\subset\Lambda}P_x\), \(H^{(N)}=\sum_{j\in\Lambda}v_j|z_j|^2+\varepsilon P^{(N)}\) on \(\mathbb C^\Lambda\). Let \(\varrho=e^{-3}\) and

\[ z_j=\bigl(I_j(1+\varrho y_j)\bigr)^{1/2}e^{-\mathrm i\theta_j}\qquad(j\in\Lambda). \tag{5.2}\]

With \(J_j=|z_j|^2\) the equations \(\mathrm i\dot z_j=\partial H/\partial\bar z_j\) become \(\dot\theta_j=\partial H/\partial J_j\), \(\dot J_j=-\partial H/\partial\theta_j\). Hence, as long as \(|y_j|<e^3\), they are the equations (2.6) of

\[ H_*:=\varrho^{-1}\Bigl(H^{(N)}-\sum_jv_jI_j\Bigr)=N+P_*,\qquad N=\sum_{j\in\Lambda}v_jI_jy_j,\qquad P_*=\frac\varepsilon\varrho P^{(N)}. \]

### 5.2 Functions of finite range

For \(L\in\mathbb N\) let \(\mathcal F_L\) be the set of all series \(F\) in \((\theta,y,\xi)\) (with index set \(\Lambda\)) such that \(|l|\le L\) and \(\operatorname{diam}\operatorname{supp}\lambda\le L\) for all \(\lambda=(l,m,\alpha)\) with \(F_\lambda\ne0\). For \(\gamma\ge0\), \(0\le\sigma\le2\) let

\[ |||F|||_{\gamma,\sigma}=\sup_{k\in\Lambda}\varepsilon_k^{-\gamma s}I_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|}. \]

It is nondecreasing in \(\gamma\) and \(\sigma\).

**Lemma 7.** *(a) \(P_*\in\mathcal F_{L_1}\) with \(L_1=\max(2R,D)\), and \(|||P_*|||_{1,2}\le C\).*

*(b) If \(F\in\mathcal F_L\), \(G\in\mathcal F_{L'}\), \(0<\delta\le1\), then \(\{F,G\}\in\mathcal F_{L+L'}\) and \(|||\{F,G\}|||_{\gamma+\gamma',\sigma-\delta}\le C'\delta^{-2}|||F|||_{\gamma,\sigma}|||G|||_{\gamma',\sigma}\), where \(C'\) depends on \(d,r,C_0,L,L',\gamma,\gamma'\) only.*

*Proof.* (a) Let \(k\in\Lambda\). Only the \(P_x\) with \(|x-k|\le R\) contribute to the sum over \(\lambda\ni k\). A monomial \(z^a\bar z^b\) of \(P_x\) becomes, with \(q=a+b\), \(2r+2\le|q|\le D\), the function \(\prod_jI_j^{q_j/2}\cdot e^{-\mathrm i(a-b)\cdot\theta}\prod_j(1+\varrho y_j)^{q_j/2}\). By (5.1) and \(I_k\le1\) the first factor is \(\le CI_k^{|q|/2}\le CI_k^{r+1}\). Moreover \((1+\varrho y_j)^{q_j/2}=\sum_m\binom{q_j/2}m\varrho^my_j^m\) with bounded binomial coefficients, and \(\sum_m(\varrho e^2)^{sm}=\sum_me^{-sm}<\infty\). Since the number of monomials of \(P_x\) and of the \(x\) is bounded, the sum over \(\lambda\ni k\) is at most \(C(\varepsilon I_k^{r+1})^s=C\varepsilon_k^sI_k^s\).

(b) We have \(\{F,G\}=\sum_kI_k^{-1}\sum_{\lambda\ni k,\,\mu\ni k}\mathrm i(l_km_k'-m_kl_k')F_\lambda G_\mu\,y_k^{-1}e_{\lambda+\mu}\), \(\lambda=(l,m,\alpha)\), \(\mu=(l',m',\alpha')\) (only terms with \(m_k+m'_k\ge1\) occur). The support of such a monomial is contained in \(\operatorname{supp}\lambda\cup\operatorname{supp}\mu\), and both sets contain \(k\). Hence its diameter is \(\le L+L'\), and if it contains \(i\) then \(|i-k|\le L+L'\). As \(|l_km_k'-m_kl'_k|\le|\lambda||\mu|\), (2.2) gives

\[ I_i^{-s}\sum_{\nu\ni i}|\{F,G\}_\nu|^se^{s(\sigma-\delta)|\nu|}\le\sum_{k:|k-i|\le L+L'}I_i^{-s}I_k^{-s}\Bigl(\frac4\delta\Bigr)^2\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|}\sum_{\mu\ni k}|G_\mu|^se^{s\sigma|\mu|}, \]

and the right hand side is at most \(\sum_k(4/\delta)^2(I_k/I_i)^s\varepsilon_k^{(\gamma+\gamma')s}|||F|||_{\gamma,\sigma}|||G|||_{\gamma',\sigma}\). Use (5.1). ∎

### 5.3 Boxes and the first exclusion of parameters

Let \(K=\lceil40/\kappa\rceil\) and \(L=KL_1\). Let \(\beta_1\in(0,1)\) be such that \(L\beta_1\le1\) and \(L\beta_1^se^{2s}\le\frac12\). These numbers depend only on the data of Theorem 1. For \(j\in J\) let \(\tau_j\in2^{-\mathbb N}\) be the number with

\[ \tfrac12\beta_1\varepsilon_j^\vartheta<\tau_j\le\beta_1\varepsilon_j^\vartheta \tag{5.3}\]

(\(\varepsilon\) small, so that \(\tau_j\le\frac12\)). For \(j\in\Lambda\) divide \([0,1]\) into intervals of length \(2\tau_j\). The products of these intervals are boxes \(B_0\subset[0,1]^\Lambda\); if \(v^0\) is the centre of \(B_0\) we write \(v_j=v_j^0+\tau_j\xi_j\), \(\xi\in[-1,1]^\Lambda\), for \(v\in B_0\). Let \(\mathcal G_N^1\) be the union of all boxes \(B_0\) such that

\[ |l\cdot v^0|\ge\max_{j\in\operatorname{supp}l}\varepsilon_j^\vartheta\qquad\text{for all }l\in\mathbb Z^\Lambda\setminus\{0\}\text{ with }|l|\le L,\ \operatorname{diam}\operatorname{supp}l\le L. \tag{5.4}\]

*We have \(\mathbb P([0,1]^\Lambda\setminus\mathcal G_N^1)\le C\varepsilon^\vartheta\).* Indeed, let (5.4) fail for the box of \(v\) and for \(l\), and let \(e_l=\max_{j\in\operatorname{supp}l}\varepsilon_j^\vartheta\). Then \(|l\cdot v|\le e_l+|l|\max_{j\in\operatorname{supp}l}\tau_j\le2e_l\). For given \(l\) this has probability at most \(4e_l\) (fix all \(v_j\) but one \(v_k\) with \(l_k\ne0\)). The number of \(l\) for which the maximum \(e_l\) is attained at a given \(j\) is at most \(C\). So the probability is at most \(C\sum_j\varepsilon_j^\vartheta\).

**Lemma 8.** *Let \(B_0\subset\mathcal G^1_N\) and let \(Y\in\mathcal F_L\) contain only monomials with \(l\ne0\). Let \(\gamma\ge\vartheta\), \(\sigma\le2\), \(|||Y|||_{\gamma,\sigma}<\infty\). Then \(F=\sum_\lambda Y_\lambda e_\lambda/(\mathrm il\cdot v)\), \(v=v^0+\tau\xi\), belongs to \(\mathcal F_L\), \(\sum_jv_j\partial_{\theta_j}F=Y\) and \(|||F|||_{\gamma-\vartheta,\sigma}\le C|||Y|||_{\gamma,\sigma}\).*

*Proof.* \(l\cdot v=l\cdot v^0(1+X)\), \(X=\sum_jl_j\tau_j\xi_j/(l\cdot v^0)\). By (5.3), (5.4) \(\tau_j\le\beta_1|l\cdot v^0|\) for \(j\in\operatorname{supp}l\), so the sum of the \(s\)-th powers of the coefficients of \(X\), weighted with \(e^{s\sigma}\), is at most \(\sum_j|l_j|^s\beta_1^se^{2s}\le\frac12\). Expanding \(1/(1+X)\) we see that \(e_\lambda/(l\cdot v)\) is a series of monomials with the same \(l\) and the same support as \(\lambda\), whose coefficients have weighted \(\ell^s\)-sum at most \(2|l\cdot v^0|^{-s}e^{s\sigma|\lambda|}\). If \(k\in\operatorname{supp}\lambda\) and \(j\in\operatorname{supp}l\), then \(|j-k|\le L\) and \(|l\cdot v^0|^{-s}\le\varepsilon_j^{-\vartheta s}\le C\varepsilon_k^{-\vartheta s}\). ∎

### 5.4 The normal form of finite order

Let \(\mathrm{ad}_FG=\{G,F\}\). By Taylor's formula in \(t\), wherever the flow is defined for \(0\le t\le1\),

\[ G\circ\varphi_F^1=\sum_{n=0}^{K}\frac1{n!}\mathrm{ad}_F^nG+\int_0^1\frac{(1-t)^K}{K!}\,(\mathrm{ad}_F^{K+1}G)\circ\varphi_F^t\,dt. \tag{5.5}\]

**Lemma 9.** *Let \(B_0\subset\mathcal G_N^1\). There are \(L'\) (depending only on \(K,L_1\)) and real \(F,Z,T',T''\in\mathcal F_{L'}\), series in \(\theta,y\) and \(\xi\), such that \(Z\) contains only monomials with \(l=0\),*

\[ |||F|||_{\kappa,3/2}\le C,\quad|||Z|||_{1,3/2}\le C,\quad|||T'|||_{1+K\kappa,3/2}\le C,\quad|||T''|||_{1+K\kappa,3/2}\le C, \]

*and, wherever \(\varphi_F^t\), \(0\le t\le1\), is defined,*

\[ H_*\circ\varphi_F^1=N+Z+T'+\int_0^1\frac{(1-t)^K}{K!}\,T''\circ\varphi_F^t\,dt. \]

*Proof.* We define \(Y^{(p)},Z^{(p)},F^{(p)}\) for \(p=1,\dots,K\) recursively by

\[ Y^{(p)}=\sum_{n\ge2}\frac1{n!}\sum_{p_1+\dots+p_n=p}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}N+\sum_{n\ge0}\frac1{n!}\sum_{p_1+\dots+p_n=p-1}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}P_*, \tag{5.6}\]

\(p_i\ge1\) (these are finite sums in which only \(F^{(p')}\) with \(p'<p\) occur; \(Y^{(1)}=P_*\)); \(Z^{(p)}\) is the part of \(Y^{(p)}\) with \(l=0\), and \(F^{(p)}\) is the solution of \(\sum_jv_j\partial_{\theta_j}F^{(p)}=Y^{(p)}-Z^{(p)}\) given by Lemma 8. Then

\[ \mathrm{ad}_{F^{(p)}}N=\{N,F^{(p)}\}=-\sum_jv_j\partial_{\theta_j}F^{(p)}=Z^{(p)}-Y^{(p)}. \tag{5.7}\]

*Claim:* \(Y^{(p)},Z^{(p)},F^{(p)}\in\mathcal F_{pL_1}\), \(|||Y^{(p)}|||_{1+(p-1)\kappa,\sigma}\le C\), \(|||F^{(p)}|||_{p\kappa,\sigma}\le C\) for some \(\sigma=\sigma^{(p)}\in[\frac74,2]\). For \(p=1\) this is Lemma 7(a) and Lemma 8 (\(1-\vartheta=\kappa\)). Let \(p\ge2\) and let the claim be true for smaller indices. In the first sum of (5.6) the innermost term is \(\mathrm{ad}_{F^{(p_n)}}N=Z^{(p_n)}-Y^{(p_n)}\), with exponent \(\gamma=1+(p_n-1)\kappa\) and range \(p_nL_1\). By Lemma 7(b) every further operator \(\mathrm{ad}_{F^{(p_i)}}\) increases \(\gamma\) by \(p_i\kappa\) and the range by \(p_iL_1\). So the terms of the first sum have \(\gamma=1+(p-1)\kappa\) and range \(pL_1\). In the second sum we start with \(P_*\), \(\gamma=1\) and range \(L_1\), and obtain \(\gamma=1+(p-1)\kappa\) and range \(pL_1\) again. The number of brackets is bounded in terms of \(K\), so the losses in \(\sigma\) can be fixed in advance such that all \(\sigma^{(p)}\ge\frac74\). Lemma 8 gives \(F^{(p)}\) with \(\gamma=1+(p-1)\kappa-\vartheta=p\kappa\). This proves the claim.

Let \(F=\sum_{p\le K}F^{(p)}\), \(Z=\sum_{p\le K}Z^{(p)}\); the bounds for \(F\) and \(Z\) follow, as \(|||\cdot|||_{\gamma,\sigma}\) is monotone in \(\gamma\). Apply (5.5) to \(G=N+P_*=H_*\) and put \(T''=\mathrm{ad}_F^{K+1}(N+P_*)\). In the finite sum of (5.5) insert \(F=\sum F^{(p)}\) and call \(p_1+\dots+p_n\), respectively \(p_1+\dots+p_n+1\), the order of \(\frac1{n!}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}N\), respectively of the same expression with \(P_*\). The term of order \(0\) is \(N\). For \(1\le p\le K\) all terms of order \(p\) occur (they have \(n\le p\le K\)), and their sum is \(Y^{(p)}+\mathrm{ad}_{F^{(p)}}N=Z^{(p)}\). Let \(T'\) be the sum of the remaining terms, which have orders \(p>K\); there are finitely many, and the computation above shows that a term of order \(p\) has \(\gamma=1+(p-1)\kappa\ge1+K\kappa\). In \(T''\) all orders are \(\ge K+1\). This gives the bounds for \(T',T''\) with \(\sigma=\frac32\). Everything is real, since \(N\) and \(P_*\) are real and the solution in Lemma 8 is real for real \(Y\). ∎

### 5.5 Application of Theorem 3

Let

\[ m_0=\Bigl\lfloor\tfrac15\log_2\tfrac1\varepsilon\Bigr\rfloor,\qquad\text{so that }\ \varepsilon^{1/5}\le2^{-m_0}\le2\varepsilon^{1/5}, \]

and let \(\varepsilon\) be small enough that \(m_0\ge m_*\) (Theorem 3). As \(\vartheta\ge\frac12\), \(\tau_j\le\varepsilon^{1/2}\le2^{-m_0}\). Let \(W_0\) be the weight of Section 3.2 for these \(\tau_j\) and \(m_0\); so \(g_{0,j}=2^{-m_0}/\tau_j\). If \(U\in\mathcal F_{L'}\), \(U_\lambda\ne0\) and \(\lambda\ni k\), then \(W_{0,k}(\lambda)=\max_j(I_k/I_j)^s\max_j(\tau_k/\tau_j)\le C\) (maxima over \(\operatorname{supp}\lambda\)) by (5.1), (5.3). Hence for \(U\in\mathcal F_{L'}\), \(\gamma\ge0\),

\[ \langle U\rangle_{W_0,k,\sigma}\le C\varepsilon_k^{\gamma s}|||U|||_{\gamma,\sigma},\qquad[U]_{W_0,\sigma}\le\sum_kW_0(\{k\})I_k^s\langle U\rangle_{W_0,k,\sigma}\le C\,|||U|||_{\gamma,\sigma}\sum_{k}\varepsilon_k^{\gamma s-1}, \tag{5.8}\]

because of (2.5) and \(W_0(\{k\})I_k^s=2^{-m_0}/\tau_k\le C\varepsilon_k^{-\vartheta}\le C\varepsilon_k^{-1}\).

Let \(B_0\subset\mathcal G^1_N\) and let \(F,Z,T',T''\) be as in Lemma 9. By (5.8) \(\sup_k\langle F\rangle_{W_0,k,3/2}\le C\varepsilon^{\kappa s}\le c_1/4\) for small \(\varepsilon\). So Lemma 2 applies with \(W=W_0\), \(\sigma=1\), \(\delta=\frac12\): \(\varphi_F^t\) maps \(D_1\) into \(D_{3/2}\) for \(|t|\le1\), and \(\varphi_F^1=(\theta+a,y+b,\xi)\) with

\[ |a_k|_{W_0,k,1},\ |b_k|_{W_0,k,1}\le C\varepsilon^{\kappa s}. \tag{5.9}\]

Let \(T=T'+\int_0^1\frac{(1-t)^K}{K!}T''\circ\varphi_F^tdt\). By (2.10), the remark on averages in Section 2.3, (5.8) and \((1+K\kappa)s-1\ge0.1+4-1>3\)

\[ [T]_{W_0,1}\le[T']_{W_0,3/2}+[T'']_{W_0,3/2}\le C\sum_k\varepsilon_k^{3}\le C\varepsilon^2\sum_k\varepsilon_k^{\vartheta}\le C\varepsilon^2 . \tag{5.10}\]

Let \(H_0\) be \(H_*\circ\varphi_F^1\) without the monomials in \(\xi\) only. Then \(H_0=\sum_j(v_j+\zeta_j)I_jy_j+R_0+Q_0\) with \(\zeta_{j,\alpha}=I_j^{-1}Z_{(0,\mathbf e_j,\alpha)}\), \(R_0\) the part of \(T\) of degree \(\le1\) (without monomials in \(\xi\) only), \(Q_0\) the part of \(Z+T\) of degree \(\ge2\) in \(y\). We check the hypotheses of Theorem 3 for small \(\varepsilon\).

*(H1).* From \(|||Z|||_{1,3/2}\le C\) we get \(\sum_\alpha|\zeta_{j,\alpha}|^se^{\frac32s|\alpha|}\le C\varepsilon_j^s\). If \(\zeta_{j,\alpha}\ne0\) then \(\operatorname{supp}\alpha\) has distance at most \(L'\) from \(j\), so \(W_{0,j}(\alpha)\le C\) and \(\tau_k^{-s}\le C\varepsilon_j^{-\vartheta s}\) for \(k\in\operatorname{supp}\alpha\). The first sum in (H1) is thus at most \(C\varepsilon_j^{s-\vartheta s}\le C\varepsilon^{\kappa s}\le1\). The second one is, by \(\alpha_k^s\leq e^{s|\alpha|}\) and (2.1), at most \(\sum_{|j-k|\le L'}(C\varepsilon_j^s)^{1/s}\le C\varepsilon_k\le C\varepsilon^\kappa\varepsilon_k^\vartheta\le\frac14\tau_k\).

*(H2), (H3).* \([R_0]_{W_0,1}\le C\varepsilon^2\le\varepsilon^{1/10}\le2^{-m_0/2}\), and by (5.8), (2.5) \(\langle Q_0\rangle_{W_0,k,1}\le C\varepsilon_k^s+C\varepsilon^2\le C\varepsilon^{0.1}\le\varepsilon^{0.08}\le2^{-0.4m_0}\).

So for every box \(B_0\subset\mathcal G_N^1\) Theorem 3 provides a set \(G(B_0)\subset B_0\) with \(\mathbb P(G(B_0)\mid B_0)\ge1-2^{-0.07m_0}\ge1-2\varepsilon^{0.014}\). Let \(\mathcal G_N'\) be the union of these sets, and denote by \(\omega^{(N)}(v)\), \(\mathbf K^{(N)}\) the frequencies and the embedding for \(v\in\mathcal G'_N\).

### 5.6 Non-resonance

\(\mathbb Z^J_{\rm fin}\setminus\{0\}\) is countable. For each of its elements \(l\) choose \(n_l\in\mathbb N_0\) such that

\[ |l|\le2^{m_{n_l}},\qquad2^{-m_{n_l}}\le\min_{j\in\operatorname{supp}l}\tau_j,\qquad\sum_{l}4\cdot2^{-m_{n_l}}\le\varepsilon, \]

and put \(t_l=2^{-2m_{n_l}}>0\). These choices depend on \(\varepsilon\), \(I\) and the data, but not on \(N\) and not on \(v\). Let \(\mathcal G_N\) be the set of all \(v\in\mathcal G_N'\) such that \(|l\cdot\omega^{(N)}(v)|>t_l\) for all \(l\in\mathbb Z^J_{\rm fin}\setminus\{0\}\) with \(\operatorname{supp}l\subset\Lambda_N\). By Theorem 3(d)

\[ \mathbb P(\mathcal G_N)\ge1-C\varepsilon^\vartheta-2\varepsilon^{0.014}-\varepsilon\ge1-C\varepsilon^{1/100}. \tag{5.11}\]

### 5.7 The torus in the original variables

Let \(v\in\mathcal G_N\). By Theorem 3(a) and since \(\varphi_F^1\) preserves the form \(\sum I_kdy_k\wedge d\theta_k\), \(t\mapsto\varphi_F^1(\mathbf K^{(N)}(\theta+t\omega^{(N)}))\) (at the parameter \(v\)) is a solution of the equations of \(H_*\). Write \(\varphi^1_F\circ\mathbf K^{(N)}(\theta)=(\theta+\hat A(\theta),\hat B(\theta))\), i.e. \(\hat A_k=A_k+a_k\circ\mathbf K^{(N)}\), \(\hat B_k=B_k+b_k\circ\mathbf K^{(N)}\). By Theorem 3(b), (5.9) and (2.7) (with the weight \(W^I\), \(\sigma=\delta=\frac12\), the substitution \((\theta,y)\mapsto(\theta+A(\theta),y+B(\theta))\), and then \(y=0\))

\[ |\hat A_k|_{k,1/2},\ |\hat B_k|_{k,1/2}\le2^{-0.2m_0}+C\varepsilon^{\kappa s}\le C\varepsilon^{0.04}+C\varepsilon^{\kappa s}\le C\varepsilon^{cs},\qquad c=\min(\kappa,\tfrac25). \]

By (5.2) the corresponding solutions of the system of \(H^{(N)}\) are \(K^{(N)}(\theta+t\omega^{(N)})\) with

\[ K_k^{(N)}(\theta)=I_k^{1/2}(1+\varrho\hat B_k)^{1/2}e^{-\mathrm i(\theta_k+\hat A_k)}=:I_k^{1/2}e^{-\mathrm i\theta_k}\bigl(1+g_k^{(N)}(\theta)\bigr), \]

and by (2.4) and the power series of \((1+x)^{1/2}\) and \(e^x\)

\[ \sum_l|g_{k,l}^{(N)}|^s\,W_k^I(l)\,e^{s|l|/2}=|g_k^{(N)}|_{k,1/2}\le C\varepsilon^{cs}\qquad(k\in\Lambda_N). \tag{5.12}\]

Finally, by Theorem 3(c), \(|\zeta_j|\le C\varepsilon_j\) and \(2^{-5m_0}\le2^5\varepsilon\),

\[ |\omega_j^{(N)}-v_j|\le C\varepsilon\qquad(j\in\Lambda_N). \tag{5.13}\]

## 6. Infinite volume: proof of Theorem 1 and Corollary 1

### 6.1 The limit

For \(v\in[0,1]^J\) let \(v|_N\) be the restriction to \(\Lambda_N\), and let \(\mathcal G\) be the set of all \(v\) with \(v|_N\in\mathcal G_N\) for infinitely many \(N\). It is a Borel set and \(\mathbb P(\mathcal G)\ge\limsup_N\mathbb P(\mathcal G_N)\ge1-C\varepsilon^{1/100}\).

Fix \(v\in\mathcal G\). For the \(N\) with \(v|_N\in\mathcal G_N\) we regard \(g_j^{(N)}\) as functions on \(\mathbb T^J\), with coefficients \(g_{j,l}^{(N)}\), \(l\in\mathbb Z^J_{\rm fin}\) (zero if \(\operatorname{supp}l\not\subset\Lambda_N\)). By (5.12), (5.13) and a diagonal argument there is a sequence \(N_1<N_2<\dots\) of such \(N\) along which \(g_{j,l}^{(N)}\to g_{j,l}\) and \(\omega_j^{(N)}\to\omega_j\) for all \(j,l\). By Fatou's lemma

\[ \sum_l|g_{j,l}|^sW_j^I(l)e^{s|l|/2}\le C\varepsilon^{cs}\qquad(j\in J). \tag{6.1}\]

Let \(j\in J\) and \(X>0\). The set \(\mathcal L_X=\{l\in\mathbb Z^J_{\rm fin}:W_j^I(l)e^{s|l|/4}\le X\}\) is finite, since \(W_j^I(l)\ge(I_j/I_i)^s\) for \(i\in\operatorname{supp}l\) and \(I_i\to0\) as \(|i|\to\infty\) by (1.2). By (2.1) and (5.12)

\[ \sum_{l\notin\mathcal L_X}|g_{j,l}^{(N)}|e^{|l|/4}\le\Bigl(\sum_{l\notin\mathcal L_X}|g^{(N)}_{j,l}|^se^{s|l|/4}\Bigr)^{1/s}\le\Bigl(\frac{C\varepsilon^{cs}}{X}\Bigr)^{1/s}, \]

uniformly in \(N\), and the same holds for \(g_{j,l}\). Hence \(g_j^{(N_i)}\to g_j:=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}\) uniformly on \(\mathbb T^J\), and \(g_j\) is continuous in the product topology. Put \(K_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))\).

### 6.2 Proof of Theorem 1

*(i)* Let \(\theta\in\mathbb T^J\), \(j\in J\). If \(B(j,2R)\subset\Lambda_N\), the \(j\)-th equation for \(H^{(N)}\) is the \(j\)-th equation of (1.1). So for large \(i\) the functions \(z^{(i)}(t)=K^{(N_i)}(\theta+t\omega^{(N_i)})\) satisfy it. We have

\[ |g_j^{(N_i)}(\theta+t\omega^{(N_i)})-g_j(\theta+t\omega)|\le\sup_{\mathbb T^J}|g_j^{(N_i)}-g_j|+|g_j(\theta+t\omega^{(N_i)})-g_j(\theta+t\omega)|\to0 \]

uniformly for \(t\) in compact sets, because the Fourier series of \(g_j\) converges absolutely and \(\omega^{(N_i)}\to\omega\) componentwise. Hence \(z^{(i)}_j(t)\to K_j(\theta+t\omega)\) locally uniformly for every \(j\), and we can pass to the limit in the integrated equations, whose right hand sides are polynomials in finitely many \(z_k,\bar z_k\).

*(ii)* follows from (5.13) and \(|l\cdot\omega|=\lim|l\cdot\omega^{(N_i)}|\ge t_l>0\).

*(iii)* follows from (6.1), (2.1) and \(W_j^I\ge1\), since \((C\varepsilon^{cs})^{1/s}=C'\varepsilon^c\); and \(\bigl||1+g_j|^2-1\bigr|\le2|g_j|+|g_j|^2\).

*(iv)* Continuity is clear. Let \(K(\theta)=K(\theta')\) and let \(d_j\in[0,\pi]\) be the distance of \(\theta_j-\theta_j'\) to \(2\pi\mathbb Z\). From \(e^{-\mathrm i(\theta_j-\theta_j')}=(1+g_j(\theta'))/(1+g_j(\theta))\) and \(|g_j|\le\frac12\) we get

\[ \tfrac2\pi d_j\le|e^{-\mathrm i(\theta_j-\theta'_j)}-1|\le2|g_j(\theta)-g_j(\theta')|\le2\sum_l|g_{j,l}||l|\,\sup_id_i\le C\varepsilon^c\sup_id_i . \]

For small \(\varepsilon\) this gives \(\sup_jd_j\le\frac12\sup_id_i\), so \(\theta=\theta'\). As \(\mathbb T^J\) is compact, \(K\) is a homeomorphism onto its image. Since \(\omega\) is rationally independent, \(\{\theta+t\omega:t\in\mathbb R\}\) is dense in \(\mathbb T^J\) by Kronecker's theorem (applied to finitely many coordinates).

*(v)* \(K_j(\theta+t\omega)=I_j^{1/2}e^{-\mathrm i(\theta_j+t\omega_j)}\sum_l(\delta_{l,0}+g_{j,l})e^{\mathrm il\cdot\theta}e^{\mathrm itl\cdot\omega}\) is an absolutely convergent series of exponentials. For small \(\varepsilon\) \(|\omega_i|\le\frac54\) for all \(i\), so \(|e^{\mathrm itl\cdot\omega}|\le e^{\frac54|l||\mathrm{Im}\,t|}\le e^{|l|/2}\) for \(|\mathrm{Im}\,t|\le\frac13\); use (iii). ∎

### 6.3 Proof of Corollary 1

Let \(0<A\le1\) and \(z=A^{1/2}\tilde z\). The system \(\mathrm i\dot z_j=v_jz_j+\partial P/\partial\bar z_j(z)\) is equivalent to

\[ \mathrm i\dot{\tilde z}_j=v_j\tilde z_j+A^r\,\frac{\partial P_A}{\partial\bar z_j}(\tilde z),\qquad P_A(z)=A^{-r-1}P(A^{1/2}z). \]

The coefficients of \(P\) of degree \(q\ge2r+2\) are multiplied by \(A^{q/2-r-1}\le1\), so \(P_A\in\mathcal P\). Theorem 1 with \(I_j=w_j^{-M}\), \(\varepsilon=A^r\) gives a set \(\mathcal G(A)\) for \(A^r\le\varepsilon_0\). Let \(q=\lceil200/r\rceil\) and \(A_i=i^{-q}\). Then \(\sum_iCA_i^{r/100}<\infty\), and by the Borel–Cantelli lemma almost every \(v\) lies in \(\mathcal G(A_i)\) for all \(i\ge i_0(v)\). Let \(A\in(A_{i+1},A_i]\), \(i\ge i_0(v)\). On the torus which belongs to \(A_i\) we have \(|z_j|^2=A_iw_j^{-M}(1+O(A_i^{rc}))\) and \(1\le A_i/A\le(1+1/i)^q\le1+C/i\le1+CA^{1/q}\). This torus has the asserted properties for \(A\), with \(c_2=\min(rc,1/q)\). ∎

## 7. Proof of Theorem 2

For \(x\in J_0\) let \(x'=x+e_1\). The pairs \(\{x,x'\}\) form a partition of \(\mathbb Z^d\), and \(P\) is a sum of functions of the pairs \((z_x,z_{x'})\). So (1.1) decouples into systems for the pairs. Fix \(x\) and put

\[ S=|z_x|^2+|z_{x'}|^2,\quad\Delta=v_x-v_{x'},\quad g=\varepsilon S^r,\quad G=2\operatorname{Re}(z_x\bar z_{x'}). \]

Since \(P_x=S^rG\), the equations of the pair are

\[ \mathrm i\dot z_x=(v_x+\varepsilon rS^{r-1}G)z_x+gz_{x'},\qquad\mathrm i\dot z_{x'}=(v_{x'}+\varepsilon rS^{r-1}G)z_{x'}+gz_x . \]

The pair Hamiltonian is invariant under a common phase rotation, so \(S\) and \(g\) are constant in time. Let \(S>0\). Multiplying both components by the same factor \(\exp\bigl(\mathrm i\int_0^t(\frac{v_x+v_{x'}}2+\varepsilon rS^{r-1}G)\bigr)\), which does not change \(|z_x|,|z_{x'}|\), we obtain functions \(a,b\) with

\[ \mathrm i\dot a=\tfrac\Delta2a+gb,\qquad\mathrm i\dot b=-\tfrac\Delta2b+ga . \]

Put \(u=(|a|^2-|b|^2)/S=(|z_x|^2-|z_{x'}|^2)/S\) and \(p+\mathrm iq=2a\bar b/S\). Then \(u^2+p^2+q^2=1\) and

\[ \dot u=-2gq,\qquad\dot p=\Delta q,\qquad\dot q=2gu-\Delta p. \]

With \(\Omega=(\Delta^2+4g^2)^{1/2}\), \(\nu=\Delta/\Omega\), \(\mu=2g/\Omega\), \(\nu^2+\mu^2=1\), the number \(\sigma=\nu u+\mu p\) is constant and \(\ddot u=-\Omega^2u+\Omega^2\nu\sigma\). Hence \(u(t)=\nu\sigma+\mathfrak a\cos(\Omega t+\phi)\), where, using \(u-\nu\sigma=\mu(\mu u-\nu p)\) and \((\mu u-\nu p)^2+q^2=1-\sigma^2\),

\[ \mathfrak a^2=(u-\nu\sigma)^2+(\dot u/\Omega)^2=\mu^2(\mu u-\nu p)^2+\mu^2q^2=\mu^2(1-\sigma^2). \]

If \(|u(t)|\le\kappa\) on a time interval of length \(2\pi/\Omega\), then \(|\nu\sigma|+|\mathfrak a|\le\kappa\), so \(1=\sigma^2+(1-\sigma^2)\le\kappa^2(\nu^{-2}+\mu^{-2})=\kappa^2/(\nu\mu)^2\). We have shown: *for every solution of the pair with \(S>0\)*

\[ \max_{0\le t\le2\pi/\Omega}|u(t)|\ \ge\ |\nu\mu|=\frac{2g|\Delta|}{\Delta^2+4g^2}. \tag{7.1}\]

*Resonant pairs.* Choose \(\kappa_0\in(0,\frac14]\) with \((1+\kappa_0)^r\le2^{1/8}\) and \((1-\kappa_0)^r\ge2^{-1/8}\). For \(k\in\mathbb N_0\) and \(x\in J_0\) let \(D_{x,k}=2^{-k}(2I_x)^r\) and let \(\mathcal A_{x,k}\) be the event \(D_{x,k}\le|v_x-v_{x'}|\le2D_{x,k}\). \(|v_x-v_{x'}|\) has the density \(2(1-t)\) on \([0,1]\). Since \(I_x\to0\), for given \(k\) and all but finitely many \(x\) we have \(D_{x,k}\le\frac14\) and \(\mathbb P(\mathcal A_{x,k})=2D_{x,k}-3D_{x,k}^2\ge D_{x,k}\). Because \(\sum_jI_j^r=\infty\) and \(I_{x'}/I_x\to1\), \(\sum_{x\in J_0}I_x^r=\infty\). For fixed \(k\) the events \(\mathcal A_{x,k}\), \(x\in J_0\), are independent. By the second Borel–Cantelli lemma, for almost every \(v\) and every \(k\in\mathbb N_0\) the event \(\mathcal A_{x,k}\) occurs for infinitely many \(x\).

Let \(v\) be such, \(\varepsilon\in(0,1]\), and let \(k\) be such that \(2^{-k-1}<\varepsilon\le2^{-k}\). Consider one of the infinitely many \(x\) for which \(\mathcal A_{x,k}\) occurs, with \(|x|\) so large that \(((I_x+I_{x'})/(2I_x))^r\in[2^{-1/8},2^{1/8}]\). Suppose that a solution satisfies \((1-\kappa_0)I_j\le|z_j|^2\le(1+\kappa_0)I_j\) for \(j=x,x'\) and \(0\le t\le2\pi/\Omega\). Then \(S^r\in[2^{-1/4},2^{1/4}](2I_x)^r\), \(g\in[2^{-5/4},2^{1/4}]D_{x,k}\), and \(|\Delta|/(2g)\in[2^{-5/4},2^{5/4}]\). Since \(|\nu\mu|=h/(1+h^2)\) with \(h=|\Delta|/(2g)\), (7.1) gives a time \(t\le2\pi/\Omega\) with

\[ |u(t)|\ge\frac{2^{5/4}}{1+2^{5/2}}>0.35 . \]

On the other hand \(|z_x|^2=(1+\epsilon_1)I_x\), \(|z_{x'}|^2=(1+\epsilon_2)I_{x'}\) with \(|\epsilon_1|,|\epsilon_2|\le\kappa_0\) imply \(|u|\le\kappa_0+o(1)\le\frac14+o(1)\) as \(|x|\to\infty\), because \(I_{x'}/I_x\to1\) and the maximum of \(|\epsilon_1-\epsilon_2|/(2+\epsilon_1+\epsilon_2)\) for \(|\epsilon_i|\le\kappa_0\) is \(\kappa_0\). For large \(|x|\) this is a contradiction. Moreover \(\Omega\ge2g\ge2\cdot2^{-1/4}\varepsilon(2I_x)^r\), so \(2\pi/\Omega\le\pi2^{1/4-r}/(\varepsilon I_x^r)\le2/(\varepsilon I_x^r)\). This proves Theorem 2. ∎

## 8. What this does and does not settle

**Settled (claimed).** The question in Bourgain's remark after (3.28) of the survey of 2004, and problem (a) of the paper of 2006 with "polynomial decay rate", for the lattice systems considered there with \(\varepsilon=0\): finite range, bounded degree \(\ge4\), one coupling constant for all sites, i.i.d. uniform \(V_j\). The format of Theorem 1 is that of the theorem of Fröhlich, Spencer and Wayne as quoted by Bourgain: for a prescribed sequence \(I_j\) of actions and a small coupling constant the torus exists with probability close to one. The decay is \(|j|^{-M}\) for every \(M>1\) (\(d=1\), quartic), and by Theorem 2 prescribed power laws with \(M\le1\) are in general impossible.

**Quantifiers.** Theorem 1 is a statement "for a prescribed sequence of actions, for most \(v\)", with *one* torus (one for each choice of the sequence). The exceptional set of \(v\) depends on the sequence. Corollary 1 is a statement for almost every \(v\) and all small amplitudes \(A\), for a fixed shape \(w_j^{-M}\). The same argument works for \(I_j=a_jw_j^{-M}\) with any fixed \(a\in[1,2]^J\); as the finite-volume good sets are described by countably many operations with \(v\) and \(a\), Fubini's theorem gives, for almost every \(v\), such tori for almost every \(a\in[1,2]^J\) (product measure) and all small \(A\). We do *not* claim that the union of the tori has positive measure in any sense, nor that for a fixed \(v\) *every* sequence of actions of the given size is realised.

**Prescribed are the actions, not the frequencies.** \(\omega\) is a function of \(v\), defined on the good set; we do not claim a result for prescribed \(\omega\).

**Sharpness.** Theorem 2 concerns power laws which are prescribed in advance (not adapted to the realisation \(v\)), a special coupling, and closeness \(||z_j|^2/I_j-1|\le\kappa_0\) for all \(j\). For a given \(v\) one may still find tori with other slowly decaying action sequences, for example sequences which are much smaller at the resonant pairs. For couplings without the relevant resonant terms tori may exist also for \(M\le d/r\). The gap between \(\sum_jI_j^{\vartheta r}<\infty\) for some \(\vartheta<1\) (Theorem 1) and \(\sum_jI_j^r=\infty\) (Theorem 2) contains no power law, but it contains sequences such as \(I_j=|j|^{-d/r}(\log|j|)^{-a}\) with \(ar>1\), which are not treated.

**Not treated.** (1) Linear hopping \(\varepsilon\ne0\) in (3.24) (problem (b) of the paper of 2006). (2) Interactions of infinite range. (3) Nonlinear Schrödinger equations, with a Fourier multiplier or with a potential \(V(x)\): the monomials there are not of finite range, and Sections 5–7 do not apply as they stand; Theorem 3 does not use the lattice structure, but its hypotheses (global \(\ell^s\)-summability of the perturbation) would have to be verified. Target (b) of the task is therefore open here. (4) Stability of the tori: the construction gives a symplectic normal form only on domains which shrink to the torus. (5) Couplings which are analytic but not polynomial, and frequencies with a law without density.

**Easy extensions.** The law of \(v\) is used only through the bound of the conditional probability of an interval for a single coordinate (Lemma 5 and Section 5.3). Independent \(v_j\) with densities \(f_j\) on \([0,1]\), \(C^{-1}\le f_j\le C\), are covered with an additional constant factor in (4.8) and Section 5.3. Condition (1.2) also covers exponentially decaying actions.

## 9. What is new and what is due to others; sources

*New (to our knowledge).* Theorems 1 and 2, Corollary 1; the use of \(\ell^s\)-quasi-norms with \(s<1\), in which a KAM iteration can be closed by taking conditional expectations of the norm of the postponed terms, with one trivial probability estimate for each single divisor; the combination with a finite-order normal form, which gives the sharp exponent.

*Due to others.*

* The problem, the class of systems and the previous results: J. Bourgain, *Recent progress on quasi-periodic lattice Schrödinger operators and Hamiltonian PDEs*, Russian Math. Surveys 59:2 (2004), 231–246, Section 3, p. 243 (read: English translation on mathnet.ru); J. Bourgain, *Nonlinear Schrödinger equation with a random potential*, Illinois J. Math. 50 (2006), 183–188, pp. 183–184 (read: Project Euclid). The theorem of Fröhlich, Spencer and Wayne (J. Stat. Phys. 42 (1986), 247–274) is quoted here from these two papers; the original is not openly available and was not read. J. Pöschel, *Small divisors with spatial structure in infinite dimensional Hamiltonian systems*, Comm. Math. Phys. 127 (1990), 351–393 (read: Project Euclid): KAM theory with weights on a spatial structure; for finite range couplings his lightest weights give \(I_j\sim e^{-\log^\gamma|j|}\), \(\gamma>1\). The problem for \(I_j\approx|j|^{-M}\) is also stated as Problem 1 in X. Yuan, arXiv:1212.4559v1.
* H. Tong and Y. Li, arXiv:2610.22072v4, treat the quintic NLS with a random Fourier multiplier and prove full-dimensional tori with actions \(\langle j\rangle^{-M}\), \(M>4\), for almost every multiplier, and non-persistence for special multipliers. Two ideas of their proof are used here in a different form: terms with too small divisors are deferred to later steps of the iteration, and the probability of a small divisor is estimated conditionally on dyadic boxes of the resolution of the preceding step. They sum over trees and "records"; here this is replaced by the \(\ell^s\)-quasi-norm. The passage from small coupling to almost every \(v\) by a sequence of couplings with ratios tending to one is also in their paper. In arXiv:2508.13501v3 the same authors construct lattice tori with polynomially decaying actions for coupling constants which depend on the site; this does not cover (3.24).
* The scheme "finite volume with uniform constants, then compactness" and the counting of resonant pairs with the Borel–Cantelli lemma are standard.
