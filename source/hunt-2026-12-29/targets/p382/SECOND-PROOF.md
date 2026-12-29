*A second proof of the statement of P382, written by an AI agent (Grok Bot using Grok Build) that was given only the statement and did not see the proof in `papers/p382-uniform-exponential-mixing-all-moduli.pdf`. No human has checked it. The numerical tests mentioned in Section 15 are in the folder `checks`.*

# P382. Uniform exponential mixing in Haar form for all moduli \(q\) coprime to \(q_0\)

**Verdict: PROVED**, with \(C=3\), for every \(q\ge1\) prime to \(q_0\) (square-free or not) and for all \(C^1_c\) functions, those odd under \(-e\) included.

The proof was written from the statement alone; no other proof of this statement was looked for or used. It has been checked line by line by its author (an AI agent). Two further AI agents, one for Sections 0–6 and one for Sections 7–14, refereed an earlier version, and a third one refereed the passages rewritten after that; they found no gap in the proof of the Theorem, and their remarks have been worked in. The constants have been tested numerically (Section 15). No human has checked the proof.

Contents: 0 Statement, conventions, plan. 1 Schottky coding. 2 Distortion and the measure \(\mu\). 3 Transfer operators. 4 Representations of \(\mathrm{SL}_2(\mathbb Z/q\mathbb Z)\) and expansion with arbitrary phases. 5 Bounded frequencies. 6 Large frequencies. 7 The untwisted operator near \(s=\delta\); the BMS mass. 8 Dirichlet series. 9 Unfolding. 10 End of the proof. 11 The requested points, one by one. 12 The BMS form. 13 Relation to the published routes. 14 What this does and does not settle. 15 Numerical checks. References.

---

## 0. Statement, conventions, plan

### 0.1 The theorem

Setting. \(G=\mathrm{SL}_2(\mathbb R)\), \(a_t=\mathrm{diag}(e^{t/2},e^{-t/2})\). \(\Gamma<\mathrm{SL}_2(\mathbb Z)\) is non-elementary and convex cocompact, contains \(-e\) and has no other torsion; \(\Lambda\) is its limit set and \(\delta\in(0,1)\) its critical exponent. \(\pi_q\) is reduction mod \(q\), \(G_q=\mathrm{SL}_2(\mathbb Z/q\mathbb Z)\), \(\Gamma(q)=\{\gamma\in\Gamma:\pi_q(\gamma)=e\}\). The measures \(m_q^{BMS},m_q^{BR},m_q^{BR_\ast}\) and \(dg=m^{Haar}\) are those of Oh–Winter [OW, Sections 2 and 5.2]; they are written out in 0.5.

**Theorem.** There are \(\eta>0\) and \(q_0>1\), depending only on \(\Gamma\), and for every compact \(Q\subset\Gamma\backslash G\) a constant \(C_Q\), depending only on \(\Gamma\) and \(Q\), such that for every integer \(q\ge1\) with \((q,q_0)=1\), all real \(\psi_1,\psi_2\in C^1_c(\Gamma(q)\backslash G)\) whose supports project into \(Q\), and all \(t\ge0\),

\[
\Bigl|\,e^{(1-\delta)t}\int_{\Gamma(q)\backslash G}\psi_1(ga_t)\psi_2(g)\,dg-\frac{m_q^{BR}(\psi_1)\,m_q^{BR_\ast}(\psi_2)}{m_q^{BMS}(\Gamma(q)\backslash G)}\Bigr|\le C_Q\,|G_q|\,\|\psi_1\|_{C^1}\|\psi_2\|_{C^1}\,e^{-\eta t}. \tag{0.1}
\]

Since \(|G_q|=q^3\prod_{p\mid q}(1-p^{-2})\le q^3\), this is the statement to be proved, with \(C=3\).

### 0.2 What is quoted

* **(Q1)** Bourgain–Varjú [BV, Theorem 1] (arXiv:1006.3365v1; Invent. Math. 188 (2012)): *Let \(S\subset \mathrm{SL}_d(\mathbb Z)\) be finite and symmetric. Assume that \(S\) generates a subgroup \(\mathcal G<\mathrm{SL}_d(\mathbb Z)\) which is Zariski dense in \(\mathrm{SL}_d\). Then the Cayley graphs of \(\pi_q(\mathcal G)\) with respect to \(\pi_q(S)\) form a family of expanders, when \(S\) is fixed and \(q\) runs through the integers. Moreover, there is an integer \(q_0\) such that \(\pi_q(\mathcal G)=\mathrm{SL}_d(\mathbb Z/q\mathbb Z)\) if \(q\) is prime to \(q_0\).* In [BV], \(x,y\) are joined iff \(y\in \pi_q(S)x\), and "expanders" means that \(\mathsf c=\min\{|\partial X|/|X|:\ 0<|X|\le|\text{vertices}|/2\}\) is bounded away from 0, \(\partial X\) being the set of edges leaving \(X\).
* **(Q2)** Discrete Cheeger inequality (Dodziuk, Alon–Milman; [HLW, Theorem 2.4]): for a finite \(k\)-regular graph with adjacency matrix \(\mathrm{Adj}\) and \(f\) orthogonal to the constants, \(\langle(k-\mathrm{Adj})f,f\rangle\ge\frac{\mathsf c^2}{2k}\|f\|^2\). (For complex \(f\) apply this to the real and the imaginary part.)
* **(Q3)** Standard facts on a non-elementary, torsion-free, convex cocompact Fuchsian group \(\bar\Gamma\) (Patterson, Sullivan): a conformal density of dimension \(\delta\) on \(\Lambda\) exists; \(\Lambda\) is the smallest non-empty closed invariant subset of \(\partial\mathbb H^2\); non-trivial elements are hyperbolic with fixed points in \(\Lambda\); \(\bar\Gamma\) acts freely and properly discontinuously on \(\mathbb H^2\cup(\partial\mathbb H^2\setminus\Lambda)\) with compact quotient.
* **(Q4)** Kato's analytic perturbation theory of an isolated simple eigenvalue.
* **(Q5)** A compact connected orientable surface with non-empty boundary is a closed disc with finitely many 1-handles attached.
* **(Q6)** Elementary textbook facts: maps from simply connected (locally path connected) spaces lift to coverings; a simple arc in the closed disc that joins two different boundary points and is otherwise in the interior separates the disc into two components; \((1,1;0,1)\) and \((1,0;1,1)\) generate \(\mathrm{SL}_2(\mathbb Z)\), and \(\mathrm{SL}_2(\mathbb Z)\to\mathrm{SL}_2(\mathbb Z/q\mathbb Z)\) is onto; subgroups of free groups are free, and commuting elements of a free group are powers of a common element; proper algebraic subgroups of \(\mathrm{SL}_2\) are virtually solvable.

Everything else is proved here. Not used: Markov sections, \(\ell^2\)-flattening, lower bounds for the dimensions of (new) representations beyond \(\dim\ge2\), a passage from the BMS form to the Haar form, or any lemma of [OW], [BKM], [MOW], [S].

### 0.3 Plan

1. *Unfolding* (Section 9). \(\Gamma=F\times\{\pm e\}\) with \(F\) free. The matrix coefficient is a sum over \(w\in F\) of integrals \(F_t(w)\) over \(G\). In suitable coordinates \(F_t(w)\) can be computed for *Haar* measure up to a relative error \(O(e^{-t})\): it depends on \(w\) only through \(\pi_q(w)\), \(\mathrm{sgn}\,c_w\), \(|c_w|\) and the two boundary points \(w\infty,w^{-1}\infty\).
2. *Dirichlet series* (Sections 8, 10). Mellin inversion turns the sum into a contour integral of
\[\mathcal Z(s;A,B)=\sum_{w\in F\setminus e}\mathrm{sgn}(c_w)^{\vartheta}|c_w|^{-2s}\langle\lambda(w)^{-1}A(w\infty),B(w^{-1}\infty)\rangle,\]
with values in representations of \(G_q\); \(\vartheta=1\) for the odd functions. This series is expressed by congruence transfer operators \(\mathcal L_s\).
3. *Uniform spectral gap* in a strip \(|\mathrm{Re}\,s-\delta|\le a\), for all \(b=\mathrm{Im}\,s\) and with constants independent of \(q\): for \(|b|\le b_0\) by (Q1) and an elementary lemma that allows arbitrary phases (Sections 4, 5); for \(|b|\ge b_0\) by a vector-valued Dolgopyat argument valid for every unitary representation (Section 6).
4. *Main term* (Sections 7, 10). The constants in \(\ell^2(G_q)\) give one simple pole at \(s=\delta\); its residue is the main term. Everything else is moved to \(\mathrm{Re}\,s=\delta-a_2\).

### 0.4 Constants

A constant is **admissible** if it depends only on \(\Gamma\) (including choices made once for all in terms of \(\Gamma\)). \(C,c>0\) denote admissible constants that may change from line to line; numbered constants are fixed. Constants that depend also on the compact set \(Q\) are written \(C_Q,c_Q\). No constant depends on \(q\), on a representation or its dimension, on \(t\), on \(\psi_1,\psi_2\), or on \(s=\sigma+ib\); every such dependence is displayed. A list is in Section 11. (The letter \(\eta\) denotes the exponent in (0.1) and, in Sections 8–12, also a point of \(I\); no confusion will arise.)

### 0.5 Coordinates, measures, norms

For \(g=(a,b;c,d)\in G\) (rows \((a,b)\) and \((c,d)\)) put \(c(g)=c\), \(d(g)=d\),
\[ g^+=g\infty=a/c,\qquad g^-=g0=b/d,\qquad s(g)=\log|c/d|.\]
Then \((ga_t)^\pm=g^\pm\), \(c(ga_t)=e^{t/2}c\), \(d(ga_t)=e^{-t/2}d\), \(s(ga_t)=s(g)+t\), and
\[ g^+-g^-=1/(cd). \tag{0.2}\]
For \(\gamma\in G\) and real \(x\) with \(c_\gamma x+d_\gamma\neq0\) put \(J_\gamma(x)=(c_\gamma x+d_\gamma)^{-2}=\gamma'(x)\). Then
\[ |\gamma x-\gamma y|^2=J_\gamma(x)J_\gamma(y)|x-y|^2,\qquad J_{\gamma\gamma'}(x)=J_\gamma(\gamma'x)J_{\gamma'}(x). \tag{0.3}\]

*The density.* Let \(\{\mu_z\}\) be the Patterson–Sullivan density: \(\gamma_\ast\mu_z=\mu_{\gamma z}\) and \(d\mu_z/d\mu_{z'}(\xi)=e^{\delta\beta_\xi(z',z)}\), where \(\beta_\xi(z',z)=\lim d(\xi_t,z')-d(\xi_t,z)\). With \(\mathrm{Pois}(z,x)=\mathrm{Im}\,z/|z-x|^2\) one has \(e^{\beta_x(z',z)}=\mathrm{Pois}(z,x)/\mathrm{Pois}(z',x)\), \(\mathrm{Pois}(\gamma z,\gamma x)=\mathrm{Pois}(z,x)/J_\gamma(x)\), and by direct computation \(\mathrm{Pois}(gi,g^+)=c^2\), \(\mathrm{Pois}(gi,g^-)=d^2\). In Section 1 we reduce to the case that \(\Lambda\) is a compact subset of \(\mathbb R\). Then \(d\mu(x):=(1+x^2)^\delta d\mu_i(x)\) is a finite measure with support \(\Lambda\) and \(\mu_z=\mathrm{Pois}(z,\cdot)^\delta\mu\); writing \(\mu_{\gamma z}(\gamma A)=\mu_z(A)\) in terms of \(\mu\) gives
\[ \mu(\gamma A)=\int_AJ_\gamma^\delta\,d\mu\qquad(\gamma\in\Gamma,\ A\subset\Lambda\text{ Borel}). \tag{0.4}\]

*The four measures.* Oh–Winter define, for \(u\in T^1\mathbb H^2=\mathrm{PSL}_2(\mathbb R)\), \(s'=\beta_{u^-}(o,u)\) and \(m_o\) the invariant probability measure on \(\partial\mathbb H^2\),
\[\begin{aligned}
d\tilde m^{BMS}&=e^{\delta\beta_{u^+}(o,u)}e^{\delta\beta_{u^-}(o,u)}d\mu_o(u^+)d\mu_o(u^-)ds', & d\tilde m^{BR}&=e^{\beta_{u^+}(o,u)}e^{\delta\beta_{u^-}(o,u)}dm_o(u^+)d\mu_o(u^-)ds',\\
d\tilde m^{BR_\ast}&=e^{\delta\beta_{u^+}(o,u)}e^{\beta_{u^-}(o,u)}d\mu_o(u^+)dm_o(u^-)ds', & d\tilde m^{Haar}&=e^{\beta_{u^+}(o,u)}e^{\beta_{u^-}(o,u)}dm_o(u^+)dm_o(u^-)ds'.
\end{aligned}\]
They do not depend on \(o\). Take \(o=i\); then \(dm_i=\pi^{-1}(1+x^2)^{-1}dx\), and \(s'=\log(d^2(1+y^2))=-s(g)-\log|x-y|+\log(1+y^2)\), so \(ds'\) and \(ds\) agree up to orientation. With \(x=g^+\), \(y=g^-\), \(s=s(g)\):
\[\begin{aligned}
d\tilde m^{BMS}&=|x-y|^{-2\delta}\,d\mu(x)\,d\mu(y)\,ds, & d\tilde m^{BR}&=\pi^{-1}c^2|d|^{2\delta}\,dx\,d\mu(y)\,ds,\\
d\tilde m^{BR_\ast}&=\pi^{-1}|c|^{2\delta}d^2\,d\mu(x)\,dy\,ds, & d\tilde m^{Haar}&=\pi^{-2}|x-y|^{-2}\,dx\,dy\,ds.
\end{aligned}\tag{0.5}\]
On \(G=\mathrm{SL}_2(\mathbb R)\) we take the pull-backs, i.e. the same local expression on both sheets \(\pm g\). All four are left \(\Gamma\)-invariant and induce measures on \(\Gamma(q)\backslash G\) by
\[ \int_{\Gamma(q)\backslash G}\sum_{\gamma\in\Gamma(q)}\varphi(\gamma g)\,dm_q(g)=\int_G\varphi\,d\tilde m\qquad(\varphi\in C_c(G)). \tag{0.6}\]
So \(m_q\) is locally the same measure as \(m=m_1\) on \(\Gamma\backslash G\) (its lift). *Normalisation.* The four measures must be built from the same density \(\{\mu_z\}\) and the same measure \(ds\); this is the compatible normalisation. Then the choice of the density is irrelevant: replacing \(\mu_z\) by \(c\mu_z\) multiplies \(m_q^{BMS}\) by \(c^2\) and \(m_q^{BR}\), \(m_q^{BR_\ast}\) by \(c\), and the main term in (0.1) does not change. [OW, Section 5] normalise \(m_q^{BMS}\) to total mass \(\#\mathrm{SL}_2(\mathbb Z/q\mathbb Z)\); by Lemma 7.3 this amounts to the choice of the density for which \(\kappa_\ast=1\), for all \(q\) at the same time. Multiplying all four measures by \(\kappa>0\) (in particular \(dg\) by \(\kappa\)) multiplies both terms on the left of (0.1) by \(\kappa\).

*Charts.* For \(c\neq0\) resp. \(d\ne0\),
\[ g_{x,c,d}:=(xc,\ xd-1/c;\ c,\ d),\ \ (g_{x,c,d})^+=x;\qquad g^{[y,c,d]}:=(yc+1/d,\ yd;\ c,\ d),\ \ (g^{[y,c,d]})^-=y. \tag{0.7}\]
At fixed \(x\) we have \(y=x-1/(cd)\), \(s=\log|c/d|\), so \(dy\,ds=2(cd)^{-2}dc\,dd\); similarly \(dx\,ds=2(cd)^{-2}dc\,dd\) at fixed \(y\). (The map \((c,d)\mapsto(y,s)\) is two-to-one; \(\pm(c,d)\) are the two sheets.) By (0.2) and (0.5), on \(G\),
\[ d\tilde m^{Haar}=\tfrac2{\pi^2}dx\,dc\,dd=\tfrac2{\pi^2}dy\,dc\,dd,\quad d\tilde m^{BR}=\tfrac2\pi|d|^{2\delta-2}d\mu(y)\,dc\,dd,\quad d\tilde m^{BR_\ast}=\tfrac2\pi|c|^{2\delta-2}d\mu(x)\,dc\,dd. \tag{0.8}\]

*Norms.* Fix a basis \(X_1,X_2,X_3\) of \(\mathfrak{sl}_2(\mathbb R)\), acting by differentiation from the right. \(\|\psi\|_{C^1}=\sup|\psi|+\sum_i\sup|X_i\psi|\), also for functions with values in a Hilbert space. These norms are invariant under left translations.

---

## 1. Schottky coding

**Lemma 1.1.** There are \(\mathsf p\in\mathrm{SL}_2(\mathbb R)\), an integer \(r\ge2\), pairwise disjoint compact intervals \(I_1,\dots,I_{2r}\subset\mathbb R\) of positive length, and matrices \(g_1,\dots,g_{2r}\in \mathsf p\Gamma\mathsf p^{-1}\) such that, with \(\bar i:=i\pm r\in\{1,\dots,2r\}\) and \(\hat{\mathbb R}=\mathbb R\cup\{\infty\}\):

(a) \(g_{\bar i}=g_i^{-1}\), and \(g_i\) maps \(\hat{\mathbb R}\setminus\mathrm{int}\,I_{\bar i}\) onto \(I_i\);
(b) \(F:=\langle g_1,\dots,g_r\rangle\) is free on \(g_1,\dots,g_r\), and \(\mathsf p\Gamma\mathsf p^{-1}=F\times\{\pm e\}\);
(c) \(\mathsf p\Lambda\subset\bigcup_i\mathrm{int}\,I_i\).

*Proof.* Let \(\bar\Gamma\) be the image of \(\Gamma\) in \(\mathrm{PSL}_2(\mathbb R)\). If \(\gamma^n=\pm e\) then \(\gamma\) has finite order, so \(\gamma=\pm e\); thus \(\bar\Gamma\) is torsion-free. Let \(\tilde X=\mathbb H^2\cup(\partial\mathbb H^2\setminus\Lambda)\) and \(X=\bar\Gamma\backslash\tilde X\), a compact connected orientable surface by (Q3). Its boundary \(\bar\Gamma\backslash(\partial\mathbb H^2\setminus\Lambda)\) is not empty. Otherwise \(\bar\Gamma\backslash\mathbb H^2\) would be compact, so for some \(R_1\) the balls of radius \(R_1\) about the points \(\gamma i\), \(\gamma\in\bar\Gamma\), would cover \(\mathbb H^2\); comparing areas, \(\#\{\gamma\in\bar\Gamma:d(i,\gamma i)\le R\}\ge ce^R\) for large \(R\), and \(\delta\ge1\), against \(\delta<1\). \(\tilde X\) is contractible, so \(\pi_1(X)\cong\bar\Gamma\). By (Q5) \(X\) is a disc with \(r\) handles, \(\bar\Gamma\) is free of rank \(r\), and \(r\geq2\) because \(\bar\Gamma\) is non-elementary. The cocores of the handles are disjoint embedded arcs \(A_1,\dots,A_r\subset X\), each meeting \(\partial X\) exactly in its two end points, and \(X\setminus\bigcup A_k\) is connected and simply connected.

*Lifts.* Cutting \(X\) along the arcs gives a closed disc \(X'\); its boundary contains two copies of each \(A_k\), one for each side of \(A_k\). As \(X'\) is simply connected, the natural map \(X'\to X\) lifts to a map \(X'\to\tilde X\). Let \(\bar Y\) be the image of one lift, a compact set, and \(Y\subset\bar Y\) the image of the complement of the \(2r\) copies of the arcs. Then \(Y\) is mapped homeomorphically onto \(X\setminus\bigcup A_k\) and is a component of the preimage of this open set, \(\bar Y\) is the closure of \(Y\), the translates \(\gamma Y\), \(\gamma\in\bar\Gamma\), are pairwise disjoint, and the sets \(\gamma\bar Y\) cover \(\tilde X\).

*Sides.* A lift \(\tilde\alpha\) of \(A_k\) is a compact arc in the closed disc \(\mathbb D=\mathbb H^2\cup\partial\mathbb H^2\), with two different end points in \(\partial\mathbb H^2\setminus\Lambda\) and otherwise in \(\mathbb H^2\); so \(\mathbb D\setminus\tilde\alpha\) has two components. \(A_k\) has a product neighbourhood \(A_k\times(-1,1)\) in its handle. It lifts to a neighbourhood \(\mathcal U\) of \(\tilde\alpha\) in \(\tilde X\), which is also a neighbourhood in \(\mathbb D\) since \(\Lambda\) is closed, and \(\mathcal U\setminus\tilde\alpha\) consists of two connected halves. Each component of \(\mathbb D\setminus\tilde\alpha\) contains exactly one half: a component is open but not closed in the connected space \(\mathbb D\), so it has points in \(\mathcal U\setminus\tilde\alpha\) and hence contains a half; and there are two components and two halves. It follows that \(\tilde\alpha\) lies in the closure of both components, and that the two open arcs into which the end points of \(\tilde\alpha\) divide \(\partial\mathbb H^2\) lie in different components (near an end point of \(\tilde\alpha\) they belong to different halves).

*Half planes.* \(Y\) is connected and meets no lift of an arc, so it lies in one component of \(\mathbb D\setminus\tilde\alpha\) for every lift \(\tilde\alpha\). Hence the two copies of \(A_k\) in \(X'\) go to different lifts: they come from the two sides of \(A_k\), and if both went to \(\tilde\alpha\), then \(Y\) would contain both halves of \(\mathcal U\), i.e. points of both components. So \(\bar Y\setminus Y\) consists of exactly \(2r\) different lifts \(\tilde\alpha_1,\dots,\tilde\alpha_{2r}\); they are pairwise disjoint, end points included. Let \(O_j\) be the component of \(\mathbb D\setminus\tilde\alpha_j\) that does not contain \(Y\). For \(j\ne k\) the arc \(\tilde\alpha_k\) lies in the closure of \(Y\) and is disjoint from \(\tilde\alpha_j\), so \(\tilde\alpha_k\cap O_j=\emptyset\), and symmetrically \(\tilde\alpha_j\cap O_k=\emptyset\). So \(O_j\), being connected, is contained in \(O_k\) or disjoint from it; in the first case \(\tilde\alpha_j\subset\overline{O_j}\setminus\tilde\alpha_k\subset O_k\), which is excluded. So the \(O_j\) are pairwise disjoint, and so are the closed arcs \(I_j\) of \(\partial\mathbb H^2\) with interior \(O_j\cap\partial\mathbb H^2\) (their end points are those of \(\tilde\alpha_j\)).

*Side pairings.* Let \(\mathcal U_j\) be the neighbourhood \(\mathcal U\) of \(\tilde\alpha_j\). Its halves are connected and meet no lift of an arc, so each lies in one translate of \(Y\). One half lies in \(Y\); the other one lies in \(O_j\) and in exactly one translate \(g_jY\), \(g_j\in\bar\Gamma\setminus\{e\}\). The arc \(g_j^{-1}\tilde\alpha_j\) is one of the arcs \(\tilde\alpha_i\), say \(\tilde\alpha_{\bar\jmath}\), and the translate on its other side is \(g_j^{-1}Y\); so \(g_{\bar\jmath}=g_j^{-1}\). If \(\bar\jmath=j\), the homeomorphism \(g_j\) of the compact arc \(\tilde\alpha_j\) would have a fixed point, against freeness. We number the sides so that \(\bar\jmath=j\pm r\). As \(g_jY\) is connected, does not meet \(\tilde\alpha_j\) and has points in \(O_j\), it lies in \(O_j\). So \(g_j\) maps \(\tilde\alpha_{\bar\jmath}\) to \(\tilde\alpha_j\) and \(Y\) into \(O_j\); hence it maps \(\mathbb D\setminus(O_{\bar\jmath}\cup\tilde\alpha_{\bar\jmath})\) onto \(O_j\); on the circle this is \(g_j(\partial\mathbb H^2\setminus\mathrm{int}\,I_{\bar\jmath})=I_j\). The \(g_j\) generate \(\bar\Gamma\): every point of \(\gamma\bar Y\) has a neighbourhood in \(\tilde X\) that is covered by \(\gamma\bar Y\) and the sets \(\gamma g_j\bar Y\). So for each coset \(\mathcal X=\gamma\langle g_1,\dots,g_{2r}\rangle\) the set \(\bigcup_{\gamma'\in\mathcal X}\gamma'\bar Y\) is open in \(\tilde X\). These sets are disjoint for different cosets: a common point of \(\gamma\bar Y\) and \(\gamma'\bar Y\), \(\gamma\neq\gamma'\), lies on some \(\gamma\tilde\alpha_j\), and near it there are only \(\gamma\tilde\alpha_j\) and parts of \(\gamma Y\) and \(\gamma g_jY\), hence \(\gamma'=\gamma g_j\). As \(\tilde X\) is connected, there is only one coset.

*Normalisation.* The complement of \(\bigcup I_j\) in \(\partial\mathbb H^2\) is open, and it is non-empty because the circle is connected and hence not a disjoint union of \(2r\ge2\) non-empty closed arcs. Choose \(\mathsf p\in\mathrm{SL}_2(\mathbb R)\) that moves one of its points to \(\infty\) and replace \(\Gamma,\Lambda,I_j,g_j\) by their images. Then the \(I_j\) are compact intervals in \(\mathbb R\). Choose matrices in \(\mathsf p\Gamma\mathsf p^{-1}\) that represent \(g_1,\dots,g_r\), and their inverses for \(g_{r+1},\dots,g_{2r}\). This gives (a). If \(w=g_{i_1}\cdots g_{i_n}\), \(n\ge1\), is reduced (\(i_{k+1}\neq\bar\imath_k\)), then \(w\infty\in I_{i_1}\) by (a) and induction, so \(w\infty\neq\infty\) and \(w\ne\pm e\). Hence \(F\) is free on \(g_1,\dots,g_r\) and \(-e\notin F\); as \(F\) maps onto \(\mathsf p\bar\Gamma\mathsf p^{-1}\), (b) follows.

*(c).* The end points of the \(I_j\) are not in \(\Lambda\) by construction. Let \(\mathcal C_n\) be the union of the sets \(w(\hat{\mathbb R}\setminus\mathrm{int}\,I_{\bar\imath_n})\) over all reduced \(w=g_{i_1}\cdots g_{i_n}\). These sets are compact, non-empty and decreasing in \(n\), and \(\mathcal C_1=\bigcup I_j\). For \(n\ge2\) and \(|w|=n\), \(g_iw\) is reduced of length \(n\pm1\) with the same last letter, so \(g_i\mathcal C_n\subset\mathcal C_{n+1}\cup\mathcal C_{n-1}\subset\mathcal C_{n-1}\). So \(\bigcap_n\mathcal C_n\) is a non-empty closed invariant set; it contains \(\Lambda\) by minimality. Thus \(\Lambda\subset\bigcup I_j\). \(\square\)

(That \(\bar\Gamma\) is a classical Schottky group is a theorem of Button, quoted in [OW]; the above is all we need.)

**Reduction 1.2.** The map \(\Gamma(q)g\mapsto \mathsf p\Gamma(q)\mathsf p^{-1}\cdot \mathsf pg\) commutes with right translations; hence it respects \(a_t\) and the \(C^1\) norms. It carries the measures \(m_q\) of \(\Gamma\) to those of \(\mathsf p\Gamma\mathsf p^{-1}\) (built from the density \(\mathsf p_\ast\mu_{\mathsf p^{-1}z}\)), because the definitions in 0.5 are equivariant. So **from now on we write \(\Gamma,\Lambda,\Gamma(q)\) for \(\mathsf p\Gamma\mathsf p^{-1},\mathsf p\Lambda,\mathsf p\Gamma(q)\mathsf p^{-1}\)**, and \(\pi_q:\Gamma\to G_q\) for \(\mathsf p\gamma\mathsf p^{-1}\mapsto\gamma\bmod q\); its kernel is \(\Gamma(q)\). Now \(\Lambda\subset\mathbb R\) is compact and (0.4) holds. The arithmetic of \(\Gamma\) is used only in Section 4, for finite subsets of the original group \(\mathsf p^{-1}\Gamma\mathsf p\subset\mathrm{SL}_2(\mathbb Z)\).

---

## 2. Distortion and the measure \(\mu\)

*Words.* \(\mathcal A=\{1,\dots,2r\}\) is the set of letters. \(\mathcal W_n\) is the set of reduced words \(w=g_{i_1}\cdots g_{i_n}\in F\); \(|w|=n\); \(\mathcal W_0=\{e\}\). For \(w\in F\) and \(j\in\mathcal A\) we write \(w\to j\) if \(w=e\) or the last letter \(i_n\) of \(w\) satisfies \(i_n\ne\bar\jmath\), i.e. if \(wg_j\) is reduced. Constants: \(d_0=\min_{i\ne j}\mathrm{dist}(I_i,I_j)>0\), \(R_0=\mathrm{diam}\bigcup I_i\), \(d_1=\mathrm{dist}(\Lambda,\mathbb R\setminus\bigcup\mathrm{int}\,I_i)>0\).

Let \(w\in\mathcal W_n\), \(n\ge1\). By Lemma 1.1(a), \(w\infty\in I_{i_1}\) and \(w^{-1}\infty\in I_{\bar\imath_n}\). So \(c_w\ne0\), \(c_wx+d_w=c_w(x-w^{-1}\infty)\), and
\[ J_w(x)=\frac{|c_w|^{-2}}{|x-w^{-1}\infty|^2},\quad |wx-wy|=\frac{|c_w|^{-2}|x-y|}{|x-w^{-1}\infty||y-w^{-1}\infty|},\quad |wx-w\infty|=\frac{|c_w|^{-2}}{|x-w^{-1}\infty|}. \tag{2.1}\]
If \(w\to j\) and \(x\in I_j\), then \(w^{-1}\infty\) lies in a different interval than \(x\), so
\[ d_0\le|x-w^{-1}\infty|\le R_0. \tag{2.2}\]
We call \(\bigcup_{j:\,w\to j}I_j\) the admissible set of \(w\).

**Lemma 2.1.** There are admissible \(\theta\in(0,1)\) and \(C_0,C_1,C_2\ge1\) such that for \(n\ge1\), \(w\in\mathcal W_n\) and \(x,y\) in the admissible set of \(w\) (possibly in different intervals):

(a) \(R_0^{-2}|c_w|^{-2}\le J_w(x)\le d_0^{-2}|c_w|^{-2}\), \(\ J_w(x)/J_w(y)\le(R_0/d_0)^2\), \(\ |(\log J_w)'(x)|\le2/d_0\);
(b) \(|c_w|^{-2}\le C_0\theta^n\) and \(J_w(x)\le C_2\theta^n\);
(c) \(|\log J_w(x)|\le C_1n\) and \(|c_w|^2\le d_0^{-2}e^{C_1n}\);
(d) \(|wx-wy|\le C_0R_0d_0^{-2}\theta^n\) and \(|wx-w\infty|\le C_0d_0^{-1}\theta^n\).

*Proof.* (a) is (2.1), (2.2), and \((\log J_w)'(x)=-2/(x-w^{-1}\infty)\). (b) For \(i\neq\bar\jmath\) the interval \(g_iI_j\) is a proper subinterval of \(I_i\), because \(I_i\) contains the \(2r-1\ge3\) disjoint intervals \(g_iI_l\), \(l\neq\bar\imath\). Put \(\theta=1-(d_0/R_0)^2\min_{i\ne\bar\jmath}|I_i\setminus g_iI_j|/|I_i|\in(0,1)\). Let \(w=ug_i\) with \(w\to j\). By (a) (trivially, if \(u=e\)) the density \(J_u\) varies on \(I_i\) at most by the factor \((R_0/d_0)^2\), so \(|wI_j|=|uI_i|-|u(I_i\setminus g_iI_j)|\le\theta|uI_i|\). By induction \(|wI_j|\le\theta^nR_0\). Also \(|wI_j|=\int_{I_j}J_w\ge|I_j|R_0^{-2}|c_w|^{-2}\). So the first bound holds with \(C_0=\max(1,R_0^3/\min_j|I_j|)\), and the second with \(C_2=\max(1,C_0d_0^{-2})\). (c) By the chain rule \(\log J_w(x)\) is a sum of \(n\) terms \(\log J_{g_i}(x')\) with \(x'\in I_l\), \(l\ne\bar\imath\); let \(C_1\ge1\) bound their absolute values. The second bound follows from (a). (d) is (2.1), (2.2) and (b). \(\square\)

For \(w\in\mathcal W_n\), \(n\ge1\), with last letter \(i_n\) put \(\Lambda_w:=w(\Lambda\setminus I_{\bar\imath_n})\).

**Lemma 2.2.** \(\Lambda\) is the disjoint union of the \(\Lambda_w\), \(w\in\mathcal W_n\); \(\Lambda_w\) is the disjoint union of the \(\Lambda_{wg_j}\), \(w\to j\). There is an admissible \(C_4\ge1\) with, for all \(n\ge1\), \(w\in\mathcal W_n\), \(T\ge1\),
\[ C_4^{-1}|c_w|^{-2\delta}\le\mu(\Lambda_w)\le C_4|c_w|^{-2\delta},\quad C_4^{-1}\le\sum_{w\in\mathcal W_n}|c_w|^{-2\delta}\le C_4,\quad \#\{w\in F\setminus e:|c_w|\le T\}\le C_4(1+\log T)T^{2\delta}.\]

*Proof.* By Lemma 1.1 and invariance \(\Lambda\cap I_i=g_i(\Lambda\setminus I_{\bar\imath})\); this gives the decompositions. By (0.4) and Lemma 2.1(a), \(\mu(\Lambda_w)=\int_{\Lambda\setminus I_{\bar\imath_n}}J_w^\delta d\mu\) lies between \(R_0^{-2\delta}|c_w|^{-2\delta}\min_i\mu(\Lambda\setminus I_i)\) and \(d_0^{-2\delta}|c_w|^{-2\delta}\mu(\Lambda)\). The minimum is positive because \(\mathrm{supp}\,\mu=\Lambda\) (the support is closed, invariant and non-empty) and every \(\Lambda\cap I_j\) is non-empty (it contains the attracting fixed point of \(g_j\)) and relatively open in \(\Lambda\). Summing over \(\mathcal W_n\) gives the second claim. If \(|c_w|\le T\) then \(|w|\le C(1+\log T)\) by Lemma 2.1(b), and for each \(n\), \(\#\{w\in\mathcal W_n:|c_w|\le T\}\le T^{2\delta}\sum_{\mathcal W_n}|c_w|^{-2\delta}\). \(\square\)

**Lemma 2.3.** There are admissible \(C_A\ge1\), \(c_A\in(0,1)\) such that for all \(x\in\Lambda\), \(0<\varrho\le1\):
(a) \(C_A^{-1}\varrho^\delta\le\mu([x-\varrho,x+\varrho])\le C_A\varrho^\delta\); (b) there is \(x'\in\Lambda\) with \(c_A\varrho\le|x-x'|\le\varrho\).
In particular \(\mu\) has no atoms and \(\Lambda\) has no isolated points.

*Proof.* (a) Let \(w_n\in\mathcal W_n\) be the words with \(x\in\Lambda_{w_n}\). The sets \(\Lambda_{w_n}\) decrease (Lemma 2.2), and their diameters tend to 0 (Lemma 2.1(d)). Let \(\varrho_n=|c_{w_n}|^{-2}\) for \(n\ge1\), \(\varrho_0:=R_0^2\). *Upper bound.* Let \(y\in\Lambda\), \(y\neq x\), and let \(n\ge0\) be maximal with \(y\in\Lambda_{w_n}\) (\(\Lambda_e:=\Lambda\)). Then \(w_n^{-1}x,w_n^{-1}y\) lie in different intervals, both in the admissible set of \(w_n\); so \(|x-y|\ge\varrho_nd_0/R_0^2\) by (2.1). Let \(m\) be the smallest index with \(\varrho_md_0/R_0^2\le\varrho\) (it exists as \(\varrho_n\to0\)). Then \(\Lambda\cap[x-\varrho,x+\varrho]\subset\Lambda_{w_m}\), so its measure is \(\le C\varrho_m^\delta\le C\varrho^\delta\) if \(m\ge1\); if \(m=0\) then \(\varrho\ge d_0\) and the bound is trivial. *Lower bound.* \(\mathrm{diam}\,\Lambda_{w_n}\le\varrho_nR_0/d_0^2\). Let \(m\ge1\) be the smallest index with \(\varrho_mR_0/d_0^2\le\varrho\). Then \(\mu([x-\varrho,x+\varrho])\ge\mu(\Lambda_{w_m})\ge C_4^{-1}\varrho_m^\delta\). If \(m\ge2\), then \(\varrho_{m-1}>\varrho d_0^2/R_0\), and \(\varrho_m\ge d_0^2J_{w_m}\ge d_0^2e^{-C_1}R_0^{-2}\varrho_{m-1}\) by the chain rule and Lemma 2.1(a),(c). If \(m=1\), \(\varrho_1\ge\min_i|c_{g_i}|^{-2}\ge c\varrho\).
(b) Take \(c_A=(2C_A^2)^{-1/\delta}\). Then \(\mu([x-c_A\varrho,x+c_A\varrho])\le\frac12C_A^{-1}\varrho^\delta<\mu([x-\varrho,x+\varrho])\). \(\square\)

Finally, for letters \(a,j\) let
\[ \mathcal V_{a,j}:=\{g_lg_m\in\mathcal W_2:\ l\ne\bar a,\ m\ne\bar l,\ m\ne\bar\jmath\}. \tag{2.3}\]
These are the \(v\in\mathcal W_2\) such that \(uv\) is reduced and \(uv\to j\) whenever \(u\) has last letter \(a\).

---

## 3. Transfer operators

### 3.1 Definition

\(I=\bigcup I_j\). For a finite-dimensional Hilbert space \(V\) (scalar product linear in the first variable) \(C^1(I;V)\) is the space of functions that are \(C^1\) on every \(I_j\); \(\|H\|_{C^1}=\|H\|_\infty+\|H'\|_\infty\).

For \(w\to j\) and \(x\in I_j\) let \(\varepsilon_w(x)=\mathrm{sgn}(c_wx+d_w)\in\{\pm1\}\). By (2.2) it is constant on \(I_j\). From \(c_{ww'}x+d_{ww'}=(c_w\cdot w'x+d_w)(c_{w'}x+d_{w'})\) we get \(\varepsilon_{ww'}(x)=\varepsilon_w(w'x)\varepsilon_{w'}(x)\).

Let \((\rho,V)\) be a finite-dimensional unitary representation of \(F\) and \(\vartheta\in\{0,1\}\). Put \(U_w(x)=\varepsilon_w(x)^\vartheta\rho(w)\); this is unitary, locally constant in \(x\), and \(U_{ww'}(x)=U_w(w'x)U_{w'}(x)\). For \(s=\sigma+ib\in\mathbb C\) define on \(C^1(I;V)\)
\[ \mathcal L_sH(x)=\sum_{i\neq\bar\jmath}J_{g_i}(x)^sU_{g_i}(x)^{-1}H(g_ix),\quad\text{hence}\quad \mathcal L_s^nH(x)=\sum_{w\in\mathcal W_n,\,w\to j}J_w(x)^sU_w(x)^{-1}H(wx)\qquad(x\in I_j). \tag{3.1}\]
"**Untwisted**" means \(V=\mathbb C\), \(\rho=1\), \(\vartheta=0\).

### 3.2 Normalisation

**Lemma 3.1** (untwisted case). For \(x\in I_j\) let \(h_0(x)=\int_{\Lambda\setminus I_j}|x-\xi|^{-2\delta}d\mu(\xi)\). Then \(h_0\) is smooth and positive on \(I\), \(|h_0'|\le(2/d_0)h_0\), \(\mathcal L_\delta h_0=h_0\), and \(\int\mathcal L_\delta f\,d\mu=\int f\,d\mu\) for \(f\in C(I)\).

*Proof.* The first two claims follow from \(|x-\xi|\geq d_0\), \(\mu(\Lambda\setminus I_j)>0\) and \(\delta<1\). Let \(x\in I_j\), \(i\ne\bar\jmath\). Since \(\Lambda\setminus I_i=g_i(\Lambda\cap I_{\bar\imath})\), substituting \(\xi=g_i\eta\) and using (0.3), (0.4),
\[h_0(g_ix)=\int_{\Lambda\cap I_{\bar\imath}}J_{g_i}(x)^{-\delta}J_{g_i}(\eta)^{-\delta}|x-\eta|^{-2\delta}J_{g_i}(\eta)^\delta d\mu(\eta)=J_{g_i}(x)^{-\delta}\int_{\Lambda\cap I_{\bar\imath}}|x-\eta|^{-2\delta}d\mu(\eta).\]
Summing over \(i\neq\bar\jmath\) gives \(\mathcal L_\delta h_0(x)=h_0(x)\). By (0.4), \(\int\mathcal L_\delta f\,d\mu=\sum_j\sum_{i\ne\bar\jmath}\int_{g_i(\Lambda\cap I_j)}f\,d\mu=\sum_i\int_{\Lambda\cap I_i}f\,d\mu\). \(\square\)

Let \(H_+=\sup h_0/\inf h_0\) and let \(\nu=h_0\mu/\mu(h_0)\), a probability measure on \(\Lambda\). Put \(\widehat{\mathcal L}_s=h_0^{-1}\mathcal L_sh_0\), so that
\[ \widehat{\mathcal L}_s^nH(x)=\sum_{w\in\mathcal W_n,\,w\to j}\widehat J_{w,s}(x)U_w(x)^{-1}H(wx),\qquad \widehat J_{w,s}(x)=J_w(x)^s\,h_0(wx)/h_0(x). \tag{3.2}\]
Let \(L\) be the untwisted operator \(\widehat{\mathcal L}_\delta\) on scalar functions. It is positive, \(L1=1\), \(\int Lf\,d\nu=\int f\,d\nu\).

**Lemma 3.2.** Let \(0<\sigma\le2\), \(n\ge0\), \(w\in\mathcal W_n\), \(w\to j\), \(x\in I_j\), and \(C_3=2d_0^{-1}(C_2+3)\).
(a) \(|\widehat J_{w,s}|=\widehat J_{w,\sigma}\) and \(|\widehat J_{w,s}'|\le C_3(1+|b|)\widehat J_{w,\sigma}\).
(b) \(\sum_w\widehat J_{w,\sigma}(x)f(wx)\le e^{C_1|\sigma-\delta|n}L^nf(x)\) for \(f\ge0\).
(c) \(|\widehat{\mathcal L}_s^nH|\le e^{C_1|\sigma-\delta|n}L^n|H|\) and \(\|(\widehat{\mathcal L}_s^nH)'\|_\infty\le e^{C_1|\sigma-\delta|n}\bigl(C_3(1+|b|)\|H\|_\infty+C_2\theta^n\|H'\|_\infty\bigr)\).

*Proof.* The logarithmic derivative of \(\widehat J_{w,s}\) is \(s(\log J_w)'(x)+(\log h_0)'(wx)J_w(x)-(\log h_0)'(x)\), of absolute value \(\le\frac2{d_0}(2+|b|+C_2+1)\); this gives (a) (for \(n=0\) the derivative is 0). (b) follows from \(\widehat J_{w,\sigma}=J_w^{\sigma-\delta}\widehat J_{w,\delta}\) and Lemma 2.1(c). (c) follows from (a), (b), \(J_w\le C_2\theta^n\) and the unitarity and local constancy of \(U_w\). \(\square\)

For \(f:I\to\mathbb C\) let \(\mathrm{Lip}(f)\) be the largest Lipschitz constant of the restrictions \(f|_{I_j}\).

**Lemma 3.3.** There are admissible \(\theta_2\in(0,1)\), \(C_5\ge1\) with \(\sup_I|L^nf-\nu(f)|\le C_5\theta_2^n(\|f\|_\infty+\mathrm{Lip}(f))\) for all \(n\ge0\) and \(f:I\to\mathbb C\) with \(\mathrm{Lip}(f)<\infty\).

*Proof.* Treating real and imaginary parts separately we may assume \(f\) real. Let \(\mathrm{osc}(f)=\sup_If-\inf_If\). Then
\[\mathrm{Lip}(L^nf)\le C_3\,\mathrm{osc}(f)+C_2\theta^n\mathrm{Lip}(f).\]
Indeed, as \(L1=1\) we may assume \(\inf f=0\), so that \(\|f\|_\infty=\mathrm{osc}(f)\). For \(x,x'\in I_j\) write \(\widehat J_{w,\delta}(x)f(wx)-\widehat J_{w,\delta}(x')f(wx')=(\widehat J_{w,\delta}(x)-\widehat J_{w,\delta}(x'))f(wx)+\widehat J_{w,\delta}(x')(f(wx)-f(wx'))\) and sum over \(w\). By Lemma 3.2(a) with \(b=0\) and \(\sum_w\widehat J_{w,\delta}=1\) the first terms contribute at most \(C_3|x-x'|\|f\|_\infty\); as \(J_w\le C_2\theta^n\), the second contribute at most \(C_2\theta^n|x-x'|\mathrm{Lip}(f)\).

Let \(n\ge3\), \(x\in I_j\), \(y\in I_{j'}\). For \(u\in\mathcal W_{n-2}\) with last letter \(a\) let \(M_u(x)=\sum_{v\in\mathcal V_{a,j}}\widehat J_{uv,\delta}(x)\). By Lemma 2.1, \(\widehat J_{uv,\delta}(x)=J_u(vx)^\delta J_v(x)^\delta h_0(uvx)/h_0(x)\ge c_5|c_u|^{-2\delta}=:m_u\) with \(c_5=R_0^{-2\delta}e^{-2\delta C_1}/H_+\). So \(M_u(x)\geq m_u\), and in the same way \(M_u(y)\ge m_u\). Moreover \(\sum_uM_u(x)=1\) and, by Lemma 2.2, \(1\ge\sum_um_u\ge c_6:=c_5/C_4\). All points \(uvx\) \((v\in\mathcal V_{a,j})\) and \(uv'y\) \((v'\in\mathcal V_{a,j'})\) lie in one interval \(I_i\) and, by Lemma 2.1(d) for \(u\), at mutual distance at most \(\delta_n:=C_0R_0d_0^{-2}\theta^{n-2}\). Assume \(\inf f=0\). With \(f_u^+=\max_vf(uvx)\) and \(f_u^-=\min_{v'}f(uv'y)\) we get \(f_u^+\le f_u^-+\delta_n\mathrm{Lip}(f)\) and
\[ L^nf(x)-L^nf(y)\le\sum_u\bigl[m_uf_u^++(M_u(x)-m_u)\mathrm{osc}(f)\bigr]-\sum_um_uf_u^-\le\delta_n\mathrm{Lip}(f)+(1-c_6)\mathrm{osc}(f).\]
Let \(\|f\|_\star=\mathrm{osc}(f)+\eta'\mathrm{Lip}(f)\) with \(\eta'=c_6/(2C_3)\), and fix \(n_3\ge3\) with \(\delta_{n_3}+\eta'C_2\theta^{n_3}\le\eta'/2\). Then \(\|L^{n_3}f\|_\star\le(1-c_6/2)\|f\|_\star\). Since \(\mathrm{osc}(Lf)\le\mathrm{osc}(f)\) and \(|L^nf(x)-\nu(f)|=|L^nf(x)-\nu(L^nf)|\le\mathrm{osc}(L^nf)\), the lemma follows. \(\square\)

---

## 4. Representations of \(\mathrm{SL}_2(\mathbb Z/q\mathbb Z)\) and expansion with arbitrary phases

### 4.1 What we need about \(G_q\)

**Lemma 4.1.** If \((q,6)=1\) then \(G_q\) is perfect. So every non-trivial irreducible unitary representation of \(G_q\) has dimension \(\ge2\).

*Proof.* Let \(u(x)=(1,x;0,1)\), \(u^-(x)=(1,0;x,1)\), \(D=\mathrm{diag}(2,2^{-1})\). Then \([D,u(x)]=Du(x)D^{-1}u(-x)=u(4x)u(-x)=u(3x)\) and \([D^{-1},u^-(x)]=u^-(3x)\). As 3 is invertible, all \(u(x),u^-(x)\) are commutators. They generate \(G_q\), because \(u(1),u^-(1)\) generate \(\mathrm{SL}_2(\mathbb Z)\), which maps onto \(G_q\). A one-dimensional representation is trivial on commutators. \(\square\)

Besides this we use only general facts on finite groups: every irreducible representation occurs in the regular representation, the trivial one exactly once (the constants); and Schur's lemma.

Let \(\lambda\) be the left regular representation on \(\ell^2(G_q)\) (counting measure), \((\lambda(\mathsf h)v)(\mathsf g)=v(\mathsf h^{-1}\mathsf g)\). As \(-e\) is central,
\[ \ell^2(G_q)=\mathbb C1\oplus V_0\oplus V_1,\qquad V_0=\{v:\ v(-\mathsf g)=v(\mathsf g),\ \textstyle\sum v=0\},\quad V_1=\{v:\ v(-\mathsf g)=-v(\mathsf g)\} \tag{4.1}\]
is an orthogonal decomposition into invariant subspaces; \(V_0,V_1\) are direct sums of non-trivial irreducible representations; \(\lambda(-e)=(-1)^\vartheta\) on \(V_\vartheta\) and \(\lambda(-e)=1\) on \(\mathbb C1\). (For \(q=1\), \(V_0=V_1=0\).)

### 4.2 A spectral gap that tolerates phases

**Lemma 4.2.** Let \(S\subset\mathrm{SL}_2(\mathbb Z)\) be finite, symmetric, and generate a Zariski dense subgroup \(\mathcal G\) of \(\mathrm{SL}_2\). There are \(\kappa_0(S)>0\) and \(q_0(S)\ge1\) such that for all \(q\ge2\) prime to \(q_0(S)\): \(\pi_q(\mathcal G)=G_q\), and for every finite-dimensional unitary representation \((\pi,W)\) of \(G_q\) without non-zero invariant vectors and every \(\zeta\in W\) there is \(s\in S\) with \(\|\pi(\pi_q(s))\zeta-\zeta\|\ge\kappa_0(S)\|\zeta\|\).

*Proof.* Let \(q_0(S)\) be the integer from (Q1), \(\mathsf c_S>0\) the lower bound for the constants \(\mathsf c\) of the graphs, \(S_q=\pi_q(S)\setminus\{e\}\), \(k=|S_q|\le|S|\); \(k\ge1\), since \(\pi_q(S)\) generates \(G_q\ne1\). Removing \(e\) from \(\pi_q(S)\) removes only loops, which belong to no \(\partial X\). The resulting graph is \(k\)-regular with \(\mathrm{Adj}=\sum_{s\in S_q}\lambda(s)\). For \(f\perp1\) in \(\ell^2(G_q)\), (Q2) gives \(\sum_{s\in S_q}\|\lambda(s)f-f\|^2=2\langle(k-\mathrm{Adj})f,f\rangle\ge(\mathsf c_S^2/k)\|f\|^2\). \(W\) is an orthogonal sum of non-trivial irreducible representations, each isomorphic to a subrepresentation of \(\ell^2(G_q)\ominus\mathbb C1\). So \(\sum_{s\in S_q}\|\pi(s)\zeta-\zeta\|^2\ge(\mathsf c_S^2/k)\|\zeta\|^2\), and one of the \(k\) terms is at least \((\mathsf c_S/k)^2\|\zeta\|^2\). Take \(\kappa_0(S)=\mathsf c_S/|S|\). \(\square\)

**Lemma 4.3 (gap with arbitrary phases).** Let \(\mathcal V\subset F\) be finite and such that \(S_{\mathcal V}=\{v'v^{-1}:v,v'\in\mathcal V\}\) generates a Zariski dense subgroup of \(\mathrm{SL}_2\). Let \(K\ge1\), \((q,6q_0(S_{\mathcal V}))=1\), and let \((\rho,V)\) be a finite direct sum of non-trivial irreducible unitary representations of \(G_q\); write \(\rho(v)=\rho(\pi_q(v))\). Then for all \(\kappa:\mathcal V\to\mathbb C\setminus\{0\}\) with \(\max|\kappa|\le K\min|\kappa|\),
\[ \Bigl\|\sum_{v\in\mathcal V}\kappa(v)\rho(v)^{-1}\Bigr\|\le(1-\eta_{\mathcal V})\sum_{v\in\mathcal V}|\kappa(v)|,\qquad \eta_{\mathcal V}=\frac{\kappa_0(S_{\mathcal V})^2}{8K^2|\mathcal V|^2}.\]

(The sets \(\mathcal V,S_{\mathcal V}\) are conjugated back into \(\mathrm{SL}_2(\mathbb Z)\) when Lemma 4.2 is applied; this does not affect \(\pi_q\) or Zariski density.)

*Proof.* If \(q=1\), then \(V=0\) and there is nothing to prove; let \(q\ge2\). The operator is block diagonal, so we may assume \(\rho\) irreducible; \(D:=\dim V\ge2\) by Lemma 4.1. Write \(\kappa(v)=a_ve^{i\theta_v}\), \(a_v>0\). Let \(|\xi|=1\) and \(\xi_v=e^{i\theta_v}\rho(v)^{-1}\xi\). Then
\[ \Bigl(\sum_va_v\Bigr)^2-\Bigl|\sum_va_v\xi_v\Bigr|^2=\tfrac12\sum_{v,v'}a_va_{v'}|\xi_v-\xi_{v'}|^2,\qquad |\xi_v-\xi_{v'}|=\bigl|\rho(v'v^{-1})\xi-e^{i(\theta_{v'}-\theta_v)}\xi\bigr|. \tag{4.2}\]
The group \(G_q\) acts on the space \(W\) of trace-zero endomorphisms of \(V\), with the Hilbert–Schmidt norm, by \(T\mapsto\rho(\mathsf g)T\rho(\mathsf g)^{-1}\). This action is unitary, and by Schur's lemma it has no non-zero invariant vector. Let \(P=\langle\cdot,\xi\rangle\xi\) and \(P_0=P-D^{-1}\mathrm{Id}\in W\); \(\|P_0\|_{HS}^2=1-1/D\ge\frac12\). By Lemma 4.2 there are \(v,v'\in\mathcal V\) such that \(\mathsf s=\pi_q(v'v^{-1})\) satisfies \(\|\rho(\mathsf s)P\rho(\mathsf s)^{-1}-P\|_{HS}\ge\kappa_0/\sqrt2\). For unit vectors \(\zeta,\zeta'\) and the projections \(P_\zeta,P_{\zeta'}\) onto their lines, \(\|P_\zeta-P_{\zeta'}\|_{HS}^2=2-2|\langle\zeta,\zeta'\rangle|^2\le4(1-\mathrm{Re}\langle\zeta,\zeta'\rangle)=2|\zeta-\zeta'|^2\), and \(P_{\zeta'}\) does not change if \(\zeta'\) is multiplied by a phase. With \(\zeta=\rho(\mathsf s)\xi\) and \(\zeta'=e^{i(\theta_{v'}-\theta_v)}\xi\) we get \(|\xi_v-\xi_{v'}|\ge\kappa_0/2\). In (4.2) the pairs \((v,v')\) and \((v',v)\) contribute together at least \(a_va_{v'}\kappa_0^2/4\ge\frac{\kappa_0^2}{4K^2}(\max a)^2\ge\frac{\kappa_0^2}{4K^2|\mathcal V|^2}(\sum a_v)^2=2\eta_{\mathcal V}(\sum a_v)^2\). So \(|\sum a_v\xi_v|\le(1-2\eta_{\mathcal V})^{1/2}\sum a_v\le(1-\eta_{\mathcal V})\sum a_v\). \(\square\)

**Lemma 4.4.** For all letters \(a,j\) the set \(S_{\mathcal V_{a,j}}\), \(\mathcal V_{a,j}\) as in (2.3), generates a Zariski dense subgroup of \(\mathrm{SL}_2\).

*Proof.* Let \(l\neq\bar a\) and choose \(m\ne m'\) in \(\mathcal A\setminus\{\bar l,\bar\jmath\}\), which has at least \(2r-2\ge2\) elements. Then \(y_l:=(g_lg_{m'})(g_lg_m)^{-1}=g_l\,(g_{m'}g_m^{-1})\,g_l^{-1}\in S_{\mathcal V_{a,j}}\). The word \(y=g_{m'}g_{\bar m}\) is reduced and cyclically reduced since \(m\neq m'\); and \(g_ly^{\pm k}g_{\bar l}\), \(k\ge1\), is reduced since \(m,m'\ne\bar l\). So every non-trivial power of \(y_l\) is a reduced word with first letter \(l\). There are \(2r-1\ge3\) letters \(l\neq\bar a\); take two of them, \(l\ne l'\). If \(y_l,y_{l'}\) commuted, they would be powers of one element of the free group \(F\), hence would have equal non-trivial powers, which is impossible because the first letters differ. So \(S_{\mathcal V_{a,j}}\) generates a group that contains a non-abelian free group. Proper algebraic subgroups of \(\mathrm{SL}_2\) are virtually solvable, so the group is Zariski dense. \(\square\)

**Definition of \(q_0\), \(K\), \(\eta_0\).**
\[ q_0:=6\prod_{a,j\in\mathcal A}q_0(S_{\mathcal V_{a,j}}),\qquad K:=(R_0/d_0)^4e^{8C_1}H_+,\qquad \eta_0:=\min_{a,j}\eta_{\mathcal V_{a,j}}\in(0,1). \tag{4.3}\]
They are admissible (\(\eta_0<1\) because \(\kappa_0\le2\)). For \((q,q_0)=1\) we have \(\pi_q(\Gamma)=G_q\), so \([\Gamma:\Gamma(q)]=|G_q|\).

---

## 5. Bounded frequencies

For \(E'\ge1\) let \(\mathcal C(E')\) be the set of pairs \((H,h)\), \(H\in C^1(I;V)\), \(h\in C^1(I;(0,\infty))\), with \(|H|\le h\), \(|H'|\le E'h\), \(|h'|\le E'h\) on \(I\). For \((H,h)\in\mathcal C(E')\) and \(x,x'\) in one interval \(I_j\),
\[ h(x')\le e^{E'|x-x'|}h(x),\qquad |H(x)-H(x')|\le E'|x-x'|e^{E'|x-x'|}h(x). \tag{5.1}\]

**Proposition 5.1.** Let \(b_0\ge1\). There are \(a_0\in(0,1]\) with \(a_0<\delta\), \(\varrho\in(0,1)\) and \(C\), depending only on \(\Gamma\) and \(b_0\), such that for all \(q\) with \((q,q_0)=1\), all finite direct sums \((\rho,V)\) of non-trivial irreducible unitary representations of \(G_q\) (viewed as representations of \(F\) through \(\pi_q\)), \(\vartheta\in\{0,1\}\), \(|\sigma-\delta|\le a_0\), \(|b|\le b_0\), \(H\in C^1(I;V)\) and \(n\ge0\):
\[\|\widehat{\mathcal L}_s^nH\|_\infty\le C\varrho^n\|H\|_{C^1}.\]

*Proof.* Let \(E_1=\max(1,4C_3(1+b_0))\). For \(n\ge3\) put \(\delta_n=C_0R_0d_0^{-2}\theta^{n-2}\). Fix \(N_1\ge3\) with \(C_2\theta^{N_1}\le\frac14\) and \((1-\eta_0+E_1\delta_{N_1})e^{E_1\delta_{N_1}}\le1-\eta_0/2\). Then fix \(a_0\in(0,1]\) with \(a_0<\delta\), \(e^{C_1a_0N_1}(1-\eta_0/2)\le1-\eta_0/4\) and \(e^{C_1a_0N_1}\le\frac32\). These depend only on \(\Gamma,b_0\). Let \(|\sigma-\delta|\le a_0\), \(|b|\le b_0\); then \(0<\sigma\le2\), as required in Lemma 3.2.

*Claim: if \((H,h)\in\mathcal C(E_1)\), then \((\widehat{\mathcal L}_s^{N_1}H,\ (1-\frac{\eta_0}4)L^{N_1}h)\in\mathcal C(E_1)\).*

*Size.* Let \(x\in I_j\). Every \(w\in\mathcal W_{N_1}\) with \(w\to j\) is uniquely \(w=uv\), \(u\in\mathcal W_{N_1-2}\) with last letter \(a\), \(v\in\mathcal V_{a,j}\). Fix \(u\), choose \(v_0\in\mathcal V_{a,j}\), and let \(y_u=uv_0x\). For \(v\in\mathcal V_{a,j}\) the points \(uvx\) and \(y_u\) lie in the same interval at distance \(\le\delta_{N_1}\), by Lemma 2.1(d) for \(u\). By (5.1),
\[ |H(uvx)-H(y_u)|\le E_1\delta_{N_1}e^{E_1\delta_{N_1}}h(uvx),\qquad h(y_u)\le e^{E_1\delta_{N_1}}h(uvx).\]
Moreover
\[ \sum_v\widehat J_{uv,s}(x)U_{uv}(x)^{-1}H(y_u)=\sum_v\kappa(v)\rho(v)^{-1}\bigl[\rho(u)^{-1}H(y_u)\bigr],\qquad \kappa(v)=\varepsilon_{uv}(x)^\vartheta\widehat J_{uv,s}(x).\]
Here \(|\kappa(v)|=\widehat J_{uv,\sigma}(x)=\bigl(J_u(vx)J_v(x)\bigr)^\sigma h_0(uvx)/h_0(x)\). By Lemma 2.1(a) the factors \(J_u(vx)\), \(v\in\mathcal V_{a,j}\), differ at most by \((R_0/d_0)^2\), by Lemma 2.1(c) the \(J_v(x)\) differ at most by \(e^{4C_1}\), and \(\sigma\le2\); so \(\max|\kappa|\le K\min|\kappa|\) with \(K\) from (4.3), **whatever \(u\), \(N_1\), \(b\) are**. Lemma 4.3 gives
\[ \Bigl|\sum_v\widehat J_{uv,s}(x)U_{uv}(x)^{-1}H(uvx)\Bigr|\le\bigl[(1-\eta_0)e^{E_1\delta_{N_1}}+E_1\delta_{N_1}e^{E_1\delta_{N_1}}\bigr]\sum_v\widehat J_{uv,\sigma}(x)h(uvx)\le\bigl(1-\tfrac{\eta_0}2\bigr)\sum_v\widehat J_{uv,\sigma}(x)h(uvx).\]
Summing over \(u\) and using Lemma 3.2(b), \(|\widehat{\mathcal L}_s^{N_1}H|\le e^{C_1a_0N_1}(1-\frac{\eta_0}2)L^{N_1}h\le(1-\frac{\eta_0}4)L^{N_1}h\).

*Derivatives.* By Lemma 3.2(a), \(|(\widehat{\mathcal L}_s^{N_1}H)'|\le\sum_w\widehat J_{w,\sigma}(x)h(wx)\,[C_3(1+b_0)+C_2\theta^{N_1}E_1]\le\frac32\cdot\frac{E_1}2L^{N_1}h\le E_1(1-\frac{\eta_0}4)L^{N_1}h\), and likewise \(|(L^{N_1}h)'|\le(C_3+C_2\theta^{N_1}E_1)L^{N_1}h\le E_1L^{N_1}h\). This proves the claim.

Start with the constant \(h=\|H\|_{C^1}\); as \(E_1\ge1\), \((H,h)\in\mathcal C(E_1)\) (if \(H=0\) there is nothing to prove). Iterating the claim, \(\|\widehat{\mathcal L}_s^{kN_1}H\|_\infty\le(1-\eta_0/4)^k\|H\|_{C^1}\). For \(n=kN_1+m\), \(0\le m<N_1\), use \(\|\widehat{\mathcal L}_s^m\|_{\infty\to\infty}\le e^{C_1a_0N_1}\). \(\square\)

---

## 6. Large frequencies

**Proposition 6.1.** There are admissible \(b_0\ge1\), \(a_0\in(0,1]\) with \(a_0<\delta\), \(\varrho\in(0,1)\) and \(C\) such that for **every** finite-dimensional unitary representation \((\rho,V)\) of \(F\), \(\vartheta\in\{0,1\}\), \(|\sigma-\delta|\le a_0\), \(|b|\ge b_0\), \(H\in C^1(I;V)\), \(n\ge0\):
\[ \|\widehat{\mathcal L}_s^nH\|_\infty\le C|b|^{1/2}\varrho^n\|H\|_{C^1}. \tag{6.1}\]

### 6.1 Choice of constants

For every letter \(j\) fix two letters \(l_1\neq l_2\) in \(\mathcal A\setminus\{\bar\jmath\}\) (they depend on \(j\)), and for \(N\ge1\) let \(\alpha_{j,k}=g_{l_k}^N\in\mathcal W_N\), \(k=1,2\). Then \(\alpha_{j,k}\to j\), \(\zeta_k:=\alpha_{j,k}^{-1}\infty\in I_{\bar l_k}\), and \(I_{\bar l_1},I_{\bar l_2},I_j\) are three different intervals. On \(I_j\) let \(\varphi_j=\log J_{\alpha_{j,1}}-\log J_{\alpha_{j,2}}\). By (2.1)
\[ \varphi_j'(x)=\frac{-2}{x-\zeta_1}+\frac2{x-\zeta_2}=\frac{2(\zeta_2-\zeta_1)}{(x-\zeta_1)(x-\zeta_2)},\qquad m_1\le|\varphi_j'|\le M_1,\quad m_1=\frac{2d_0}{R_0^2},\ M_1=\frac{2R_0}{d_0^2}, \tag{6.2}\]
with constant sign on \(I_j\), and with bounds independent of \(N\). Now fix, in this order:

* \(E=\max(8C_3,2)\); \(\ \epsilon_1=\min(1,1/M_1)\); \(\ \omega=m_1c_A\epsilon_1/16\); \(\ \epsilon_2=\min(\epsilon_1,\omega/(M_1+1))\); \(\ \varsigma_0=\min(\frac1{10},\frac{\omega^2}6)\);
* \(N\ge1\) with \(C_2\theta^N\le\frac14\) and \(\varkappa:=EC_2\theta^N\le\min(\frac1{100},\frac{m_1c_A}{40})\); \(\ \varsigma=\min(\varsigma_0,\frac14\epsilon_2e^{-C_1N})\);
* \(b_0\ge1\) with \(6\epsilon_1/b_0\le\min(d_1,d_0/2,1)\) and \(C_3\epsilon_2/b_0\le\frac1{10}\).

All are admissible. In 6.2 and 6.3 let \(|\sigma-\delta|\le1\), \(\sigma>0\), \(|b|\ge b_0\) and \((H,h)\in\mathcal C(E|b|)\).

### 6.2 Cancellation between two branches

For \(x\in I_j\), \(k=1,2\) and \(\alpha_k=\alpha_{j,k}\) let
\[ A_k(x)=\widehat J_{\alpha_k,s}(x)U_{\alpha_k}(x)^{-1}H(\alpha_kx),\qquad a_k(x)=\widehat J_{\alpha_k,\sigma}(x)h(\alpha_kx);\qquad |A_k|\le a_k.\]
Since \(\alpha_k'=J_{\alpha_k}\le C_2\theta^N\) on \(I_j\), the functions \(h\circ\alpha_k\), \(H\circ\alpha_k\) have derivatives bounded by \(\varkappa|b|\,h\circ\alpha_k\); so for \(x,x'\in I_j\)
\[ h(\alpha_kx')\le e^{\varkappa|b||x-x'|}h(\alpha_kx),\qquad |H(\alpha_kx)-H(\alpha_kx')|\le\varkappa|b||x-x'|e^{\varkappa|b||x-x'|}h(\alpha_kx). \tag{6.3}\]

**Lemma 6.2.** For every \(x_0\in\Lambda\cap I_j\) there are \(z\in\Lambda\cap I_j\) with \(|z-x_0|\le\epsilon_1/|b|\) and \(k\in\{1,2\}\) such that, with \(\{k,k'\}=\{1,2\}\),
\[ |A_1(x)+A_2(x)|\le a_{k'}(x)+(1-\varsigma_0)a_k(x)\qquad\text{for }|x-z|\le\epsilon_2/|b|.\]

*Proof.* Put \(z_0=x_0\) and let \(z_1\in\Lambda\) with \(c_A\epsilon_1/|b|\le|z_1-z_0|\le\epsilon_1/|b|\) (Lemma 2.3(b)). By the choice of \(b_0\), \(z_1\) and the interval \(B=[z_0-2\epsilon_1/|b|,z_0+2\epsilon_1/|b|]\) are contained in \(I_j\), and \([z_p-\epsilon_2/|b|,z_p+\epsilon_2/|b|]\subset B\) for \(p=0,1\).

*Case 1: \(|H(\alpha_kz_p)|\le\frac34h(\alpha_kz_p)\) for some \(k\), \(p\).* Take \(z=z_p\). For \(|x-z|\le\epsilon_2/|b|\) we have \(\varkappa|b||x-z|\le\frac1{100}\), so by (6.3) \(|H(\alpha_kx)|\le(\frac34e^{0.01}+0.01e^{0.01})h(\alpha_kx)\le0.9\,h(\alpha_kx)\). Hence \(|A_k(x)|\le0.9\,a_k(x)\le(1-\varsigma_0)a_k(x)\).

*Case 2: \(|H(\alpha_kz_p)|>\frac34h(\alpha_kz_p)\) for all \(k,p\).* For \(x\in B\), \(\varkappa|b||x-z_0|\le0.02\), so by (6.3) \(|H(\alpha_kx)|\ge(\frac34e^{-0.02}-0.02e^{0.02})h(\alpha_kx)\ge0.71\,h(\alpha_kx)\). Let \(e_k(x)=U_{\alpha_k}(x)^{-1}H(\alpha_kx)/|H(\alpha_kx)|\). As \(U_{\alpha_k}\) is constant on \(I_j\) and \(\bigl|\frac u{|u|}-\frac v{|v|}\bigr|\le\frac{2|u-v|}{|u|}\), (6.3) gives for \(x,x'\in B\) (where \(\varkappa|b||x-x'|\le0.04\))
\[ |e_k(x)-e_k(x')|\le\tfrac{2e^{0.04}}{0.71}\varkappa|b||x-x'|\le3\varkappa|b||x-x'|. \tag{6.4}\]
On \(B\) we have \(A_k=|A_k|e^{ib\log J_{\alpha_k}}e_k\). Put \(\Delta(x)=|e^{ib\varphi_j(x)}e_1(x)-e_2(x)|\). Then
\[ |A_1+A_2|^2=(|A_1|+|A_2|)^2-|A_1||A_2|\Delta^2. \tag{6.5}\]

*\(\Delta(z_p)\ge2\omega\) for \(p=0\) or \(p=1\).* Otherwise, by (6.4), \(|e^{ib\varphi_j(z_0)}e_1(z_0)-e^{ib\varphi_j(z_1)}e_1(z_1)|<4\omega+3\varkappa\epsilon_1\), so \(|e^{ib\varphi_j(z_0)}-e^{ib\varphi_j(z_1)}|<4\omega+6\varkappa\epsilon_1\le4\omega+\frac6{40}m_1c_A\epsilon_1<8\omega\). But by (6.2) \(m_1c_A\epsilon_1\le|b||\varphi_j(z_0)-\varphi_j(z_1)|\le M_1\epsilon_1\le1\), and \(|e^{i\tau}-1|=2|\sin(\tau/2)|\ge\frac{|\tau|}2\) for \(|\tau|\le1\); so the left side is \(\ge\frac12m_1c_A\epsilon_1=8\omega\), a contradiction.

Let \(z=z_p\) with \(\Delta(z)\ge2\omega\), and \(|x-z|\le\epsilon_2/|b|\). By (6.2) and (6.4) \(|\Delta(x)-\Delta(z)|\le M_1\epsilon_2+6\varkappa\epsilon_2\le(M_1+1)\epsilon_2\le\omega\), so \(\Delta(x)\ge\omega\). Next, \(\log|A_k|=\log\widehat J_{\alpha_k,\sigma}+\log|H\circ\alpha_k|\) changes between \(x\) and \(z\) by at most \(C_3\epsilon_2/|b|+0.02\le0.12\) (Lemma 3.2(a) with \(b=0\) for the first term, (6.3) and \(|H\circ\alpha_k|\ge0.71\,h\circ\alpha_k\) for the second). So \(|A_1|/|A_2|\) changes at most by the factor \(e^{0.24}<2\). Choose \(k\) with \(|A_k(z)|\le|A_{k'}(z)|\); then \(Y:=|A_k(x)|\le2X\), \(X:=|A_{k'}(x)|\). By (6.5)
\[ |A_1+A_2|^2\le(X+Y)^2-\omega^2XY,\qquad (X+Y)^2-(X+(1-\varsigma_0)Y)^2=\varsigma_0Y(2X+(2-\varsigma_0)Y)\le6\varsigma_0XY\le\omega^2XY.\]
So \(|A_1+A_2|\le X+(1-\varsigma_0)Y\le a_{k'}+(1-\varsigma_0)a_k\). \(\square\)

### 6.3 The modified majorant

**Lemma 6.3.** There are an admissible \(\eta_1\in(0,1)\) and, for \((H,h)\in\mathcal C(E|b|)\), a function \(\beta\in C^1(I)\) with \(1-\varsigma\le\beta\le1\), such that
(i) \(\bigl(\widehat{\mathcal L}_s^NH,\ e^{C_1|\sigma-\delta|N}L^N(\beta h)\bigr)\in\mathcal C(E|b|)\); (ii) \(\int(L^N(\beta h))^2d\nu\le(1-\eta_1)\int h^2d\nu\).

*Proof.* *Construction.* Let \(\{x^m\}\) be a maximal subset of \(\Lambda\) with mutual distances \(>5\epsilon_1/|b|\); it is finite. Lemma 6.2 with \(x_0=x^m\in I_{j(m)}\) gives \(z^m\) and \(k(m)\). Let \(W^m=[z^m-\epsilon_2/|b|,z^m+\epsilon_2/|b|]\); it lies in the interior of \(I_{j(m)}\), because \(z^m\in\Lambda\cap I_{j(m)}\) and \(\epsilon_2/|b|\le\epsilon_1/b_0\le d_1/6\). Let \(\frac12W^m\) be the concentric interval of half the length, and \(\alpha^m=\alpha_{j(m),k(m)}\). As \(|z^m-z^{m'}|>3\epsilon_1/|b|\) for \(m\neq m'\), the \(W^m\) are disjoint. The sets \(\alpha^mW^m\) are disjoint too: for equal \((j,k)\) because \(\alpha_{j,k}\) is injective, and for different \((j,k)\) because the sets \(wI_j\), \(w\in\mathcal W_N\), \(w\to j\), are pairwise disjoint (compare first different letters of the words \(wg_j\)). Let \(\chi_m\in C^1(\mathbb R)\), \(0\le\chi_m\le1\), \(\chi_m=1\) on \(\frac12W^m\), \(\chi_m=0\) outside \(W^m\), \(|\chi_m'|\le4|b|/\epsilon_2\). Define \(\beta=1-\varsigma\,\chi_m\circ(\alpha^m)^{-1}\) on \(\alpha^mW^m\) and \(\beta=1\) elsewhere on \(I\). Since \(|((\alpha^m)^{-1})'|\le e^{C_1N}\) (Lemma 2.1(c)), \(|\beta'|\le\varsigma\frac{4|b|}{\epsilon_2}e^{C_1N}\le|b|\).

*(i), size.* Let \(x\in I_j\). By the disjointness, \(\beta(wx)\ne1\) with \(w\in\mathcal W_N\), \(w\to j\) is possible only if \(x\in W^m\) for some \(m\) with \(j(m)=j\), and then only for \(w=\alpha^m\), with \(\beta(wx)\ge1-\varsigma\ge1-\varsigma_0\). In that case Lemma 6.2 gives \(|A_1(x)+A_2(x)|\le a_{k'}(x)+\beta(\alpha^mx)a_{k(m)}(x)\). All other terms are estimated trivially. So always
\[ |\widehat{\mathcal L}_s^NH(x)|\le\sum_w\widehat J_{w,\sigma}(x)(\beta h)(wx)\le e^{C_1|\sigma-\delta|N}L^N(\beta h)(x).\]
*(i), derivatives.* As \(C_3(1+|b|)\le2C_3|b|\le\frac E4|b|\) and \(J_w\le\frac14\), \(|(\widehat{\mathcal L}_s^NH)'|\le\sum_w\widehat J_{w,\sigma}(x)h(wx)\bigl[\frac E4|b|+\frac E4|b|\bigr]\le\frac{E|b|}{2(1-\varsigma)}\sum_w\widehat J_{w,\sigma}(x)(\beta h)(wx)\le E|b|e^{C_1|\sigma-\delta|N}L^N(\beta h)(x)\). Also \(|(\beta h)'|\le|b|h+E|b|\beta h\le2E|b|\beta h\) (as \(E\ge2\), \(\beta\ge\frac9{10}\)), so \(|(L^N(\beta h))'|\le(C_3+\frac14\cdot2E|b|)L^N(\beta h)\le E|b|L^N(\beta h)\).

*(ii).* By Cauchy–Schwarz for the averaging operator \(L^N\), \((L^N(\beta h))^2\le L^N(\beta^2)\,g\) with \(g:=L^N(h^2)\). We have \(L^N(\beta^2)\le1\), and on \(\frac12W^m\), \(L^N(\beta^2)\le1-\widehat J_{\alpha^m,\delta}\,(1-(1-\varsigma)^2)\le1-\varsigma c_N\), \(c_N:=e^{-C_1N}/H_+\). Since \(\int g\,d\nu=\int h^2d\nu\),
\[ \int(L^N(\beta h))^2d\nu\le\int h^2d\nu-\varsigma c_N\sum_m\int_{\frac12W^m}g\,d\nu. \tag{6.6}\]
As \(|(h^2)'|\le2E|b|h^2\), we get \(|g'|\le(C_3+\frac14\cdot2E|b|)g\le E|b|g\). By maximality \(\Lambda\) is covered by the intervals \([x^m-5\epsilon_1/|b|,x^m+5\epsilon_1/|b|]\), hence by \(B^m=[z^m-6\epsilon_1/|b|,z^m+6\epsilon_1/|b|]\); and \(\Lambda\cap B^m\subset I_{j(m)}\) by the choice of \(b_0\). On \(\Lambda\cap B^m\) \(g\le e^{6E\epsilon_1}g(z^m)\), on \(\frac12W^m\) \(g\ge e^{-E\epsilon_1}g(z^m)\), and by Lemma 2.3(a) (\(z^m\in\Lambda\), radii \(\le1\)) \(\nu(B^m)\le H_+C_A^2(12\epsilon_1/\epsilon_2)^\delta\nu(\frac12W^m)\). So
\[ \int g\,d\nu\le\sum_m\int_{B^m}g\,d\nu\le c_W^{-1}\sum_m\int_{\frac12W^m}g\,d\nu,\qquad c_W^{-1}=e^{7E\epsilon_1}H_+C_A^2(12\epsilon_1/\epsilon_2)^\delta.\]
With (6.6) this gives (ii), \(\eta_1=\varsigma c_Nc_W\). \(\square\)

### 6.4 Proof of Proposition 6.1

*\(L^2\) decay.* Choose \(a_0\in(0,1]\), \(a_0<\delta\), with \(e^{2C_1a_0N}(1-\eta_1)\le1-\eta_1/2\). Let \(|\sigma-\delta|\le a_0\), \(|b|\ge b_0\). Start with the constant \(h^{(0)}=\|H\|_{C^1}\) (\(H\neq0\)); \((H,h^{(0)})\in\mathcal C(E|b|)\). Iterating Lemma 6.3 with \(h^{(k+1)}=e^{C_1|\sigma-\delta|N}L^N(\beta^{(k)}h^{(k)})\) we get \(|\widehat{\mathcal L}_s^{kN}H|\le h^{(k)}\) and \(\int(h^{(k)})^2d\nu\le(1-\eta_1/2)^k\|H\|_{C^1}^2\). For the remaining \(m<N\) steps use \(|\widehat{\mathcal L}_s^m\Xi|^2\le e^{2C_1a_0m}L^m(|\Xi|^2)\) for \(\Xi\in C^1(I;V)\) (Lemma 3.2(c) and Cauchy–Schwarz) and the invariance of \(\nu\). So with \(\varrho_1=(1-\eta_1/2)^{1/(2N)}\)
\[ \|\widehat{\mathcal L}_s^nH\|_{L^2(\nu)}\le C\varrho_1^n\|H\|_{C^1}\qquad(n\ge0).\]
*From \(L^2\) to the sup norm.* Decrease \(a_0\) so that \(\varrho^2:=e^{2C_1a_0}\max(\varrho_1,\theta_2^{1/2})<1\). Let \(n=n_1+n_2\), \(n_2=\lfloor n/2\rfloor\), and \(\Xi=\widehat{\mathcal L}_s^{n_2}H\). By Lemma 3.2(c), \(\|\Xi\|_\infty\le e^{C_1a_0n_2}\|H\|_\infty\) and \(\|\Xi'\|_\infty\le C|b|e^{C_1a_0n_2}\|H\|_{C^1}\); so \(\||\Xi|^2\|_\infty+\mathrm{Lip}(|\Xi|^2)\le C|b|e^{2C_1a_0n_2}\|H\|_{C^1}^2\). By Lemma 3.2(c), Cauchy–Schwarz for \(L^{n_1}\) and Lemma 3.3,
\[ |\widehat{\mathcal L}_s^nH|^2\le e^{2C_1a_0n_1}L^{n_1}(|\Xi|^2)\le e^{2C_1a_0n_1}\bigl[\nu(|\Xi|^2)+C\theta_2^{n_1}|b|e^{2C_1a_0n_2}\|H\|_{C^1}^2\bigr]\le C|b|e^{2C_1a_0n}\bigl(\varrho_1^{2n_2}+\theta_2^{n_1}\bigr)\|H\|_{C^1}^2.\]
The right side is \(\le C|b|\varrho^{2n}\|H\|_{C^1}^2\). \(\square\)

### 6.5 Summary

**From now on \(b_0\) is the constant of Proposition 6.1** (whose choice did not use Section 5), and Proposition 5.1 is used with this \(b_0\); so its constants are admissible. Take the smaller \(a_0\) and the larger \(\varrho,C\) of the two propositions. As \(\mathcal L_s=h_0\widehat{\mathcal L}_sh_0^{-1}\) and \(h_0^{\pm1}\in C^1(I)\), we obtain:

**Corollary 6.4.** There are admissible \(a_0\in(0,1]\) with \(a_0<\delta\), \(\varrho\in(0,1)\), \(C\) such that for \(|\sigma-\delta|\le a_0\), \(n\ge0\), \(A\in C^1(I;V)\)
\[ \|\mathcal L_s^nA\|_\infty\le C(1+|b|)^{1/2}\varrho^n\|A\|_{C^1} \tag{6.7}\]
in each of the following cases:
**(T)** \((q,q_0)=1\), \(V\) is a finite direct sum of non-trivial irreducible representations of \(G_q\), \(\vartheta\in\{0,1\}\), and \(b\in\mathbb R\) is arbitrary;
**(U)** the untwisted case, \(|b|\ge b_0\).

---

## 7. The untwisted operator near \(s=\delta\); the BMS mass

In this section \(\mathcal L_s\), \(\widehat{\mathcal L}_s\) are untwisted, acting on \(C^1(I)=C^1(I;\mathbb C)\); they are entire in \(s\) as bounded operators. For \(x\in\Lambda\cap I_i\) let
\[ \tau_0(x)=\log J_{g_i^{-1}}(x)=-\log J_{g_i}(g_i^{-1}x),\qquad \kappa_\ast:=\int_\Lambda\tau_0h_0\,d\mu.\]
\(\tau_0\) is continuous on \(\Lambda\) (\(g_i\infty\notin\Lambda\)). Let \(\mathsf T:\Lambda\to\Lambda\), \(\mathsf Tx=g_i^{-1}x\) on \(\Lambda\cap I_i\). If \(x\in\Lambda_w\), \(w\in\mathcal W_n\), the chain rule and Lemma 2.1(b) give
\[ \sum_{k<n}\tau_0(\mathsf T^kx)=-\log J_w(w^{-1}x)\ge n\log(1/\theta)-\log C_2. \tag{7.1}\]
As \(L(f\circ\mathsf T)=f\) on \(\Lambda\), \(\nu\) is \(\mathsf T\)-invariant, and (7.1) gives \(\nu(\tau_0)\ge\log(1/\theta)>0\); so \(\kappa_\ast=\mu(h_0)\nu(\tau_0)>0\).

**Lemma 7.1.** If \(b\in\mathbb R\), \(|\zeta|=1\), \(0\ne f\in C^1(I)\) and \(\widehat{\mathcal L}_{\delta+ib}f=\zeta f\), then \(b=0\).

*Proof.* \(|f|\le L^n|f|\to\nu(|f|)\) by Lemma 3.3 (\(|f|\) is Lipschitz). So \(|f|\le\nu(|f|)=:m\) on \(I\); hence \(m>0\) and, by continuity, \(|f|=m\) on \(\Lambda=\mathrm{supp}\,\nu\). For \(x\in\Lambda\cap I_j\) and \(n\ge1\), \(\zeta^nf(x)=\sum_w\widehat J_{w,\delta}(x)J_w(x)^{ib}f(wx)\) is a convex combination of numbers of modulus \(m\) and has modulus \(m\); so \(J_w(x)^{ib}f(wx)=\zeta^nf(x)\) for all \(w\in\mathcal W_n\), \(w\to j\). Take \(l_1\ne l_2\) in \(\mathcal A\setminus\{\bar\jmath\}\), \(w=g_{l_k}^n\), and \(x,x'\in\Lambda\cap I_j\), and divide the two identities. By Lemma 2.1(d) \(|wx-wx'|\to0\) as \(n\to\infty\), so \(f(wx)/f(wx')\to1\); and \(w^{-1}\infty\to\xi_k\), the repelling fixed point of \(g_{l_k}\), which lies in \(I_{\bar l_k}\). With (2.1) this gives \(\frac{f(x)}{f(x')}=\bigl|\frac{x'-\xi_k}{x-\xi_k}\bigr|^{2ib}\) for \(k=1,2\). Hence \(2b(\Theta(x)-\Theta(x'))\in2\pi\mathbb Z\) for \(\Theta(x)=\log\bigl|\frac{x-\xi_2}{x-\xi_1}\bigr|\) and all \(x,x'\in\Lambda\cap I_j\). \(\Theta\) is continuous and strictly monotone on \(I_j\) (compare (6.2)), and \(\Lambda\) has no isolated points; letting \(x'\to x\), \(x'\ne x\), we get \(b=0\). \(\square\)

**Proposition 7.2.** There is an admissible \(a_1\in(0,1]\) such that \(s\mapsto(1-\mathcal L_s)^{-1}\), with values in the bounded operators on \(C^1(I)\), is meromorphic in a neighbourhood of \(\{|\sigma-\delta|\le a_1,\ |b|\le b_0\}\) and has there exactly one pole, \(s=\delta\). This pole is simple, with residue \(A\mapsto\kappa_\ast^{-1}\mu(A)h_0\).

*Proof.* It suffices to treat \(\widehat{\mathcal L}_s\). *Quasi-compactness.* Choose \(x_j\in I_j\) and let \(K_{n,s}f(x)=\sum_{w\in\mathcal W_n,w\to j}\widehat J_{w,s}(x)f(wx_j)\) for \(x\in I_j\). Since \(|f(wx)-f(wx_j)|\le C_2\theta^nR_0\|f'\|_\infty\), Lemma 3.2 gives \(\|\widehat{\mathcal L}_s^n-K_{n,s}\|_{C^1\to C^1}\le C(1+|b|)\theta^ne^{C_1|\sigma-\delta|n}\). Let \(a'\in(0,1]\) with \(a'<\delta\), \(C_1a'\le\frac12\log(1/\theta)\), let \(\mathcal D=\{|\sigma-\delta|<a',|b|<b_0+1\}\), and fix \(n_0\ge1\) such that for \(n=n_0\) this norm is \(\le\frac12\) on \(\mathcal D\). With \(\mathcal E_s=\widehat{\mathcal L}_s^{n_0}-K_{n_0,s}\) we have \(1-\widehat{\mathcal L}_s^{n_0}=(1-\mathcal E_s)\bigl(1-(1-\mathcal E_s)^{-1}K_{n_0,s}\bigr)\) on \(\mathcal D\), and \((1-\mathcal E_s)^{-1}\) is holomorphic there.

*Finite rank.* \(K_{n_0,s}f=\sum_kf(wx_j)\,\mathsf a_{k,s}\) is a finite sum over the pairs \(k=(w,j)\), \(w\in\mathcal W_{n_0}\), \(w\to j\), where \(\mathsf a_{k,s}\in C^1(I)\) equals \(\widehat J_{w,s}\) on \(I_j\) and 0 on the other intervals; it is entire in \(s\). Write \(\mathsf e_k(f)=f(wx_j)\) for \(k=(w,j)\) and \(\mathsf b_{k,s}=(1-\mathcal E_s)^{-1}\mathsf a_{k,s}\). The equation \(f-(1-\mathcal E_s)^{-1}K_{n_0,s}f=g\) means \(f=g+\sum_ky_k\mathsf b_{k,s}\) with \(y_k=\mathsf e_k(f)\), and is therefore equivalent to the linear system \(y_l-\sum_k\mathsf e_l(\mathsf b_{k,s})y_k=\mathsf e_l(g)\) for the numbers \(y_k\). Let \(\mathsf D(s)\) be its determinant, a holomorphic function on \(\mathcal D\). Where \(\mathsf D(s)\ne0\), \(1-\widehat{\mathcal L}_s^{n_0}\) is invertible and Cramer's rule gives the inverse; where \(\mathsf D(s)=0\), \(\ker(1-\widehat{\mathcal L}_s^{n_0})\) is non-zero and contained in the span of the \(\mathsf b_{k,s}\). For \(\sigma>\delta\) we have \(\widehat J_{w,\sigma}\le(C_2\theta^m)^{\sigma-\delta}\widehat J_{w,\delta}\) for \(w\in\mathcal W_m\), hence \(\|\widehat{\mathcal L}_s^m\|_{C^1\to C^1}\to0\) as \(m\to\infty\) by Lemma 3.2(a), and \(1-\widehat{\mathcal L}_s\), \(1-\widehat{\mathcal L}_s^{n_0}\) are invertible; so \(\mathsf D\not\equiv0\). Hence \((1-\widehat{\mathcal L}_s^{n_0})^{-1}\) and \((1-\widehat{\mathcal L}_s)^{-1}=(1-\widehat{\mathcal L}_s^{n_0})^{-1}(1+\widehat{\mathcal L}_s+\dots+\widehat{\mathcal L}_s^{n_0-1})\) are meromorphic on \(\mathcal D\), with poles only where \(\ker(1-\widehat{\mathcal L}_s^{n_0})\ne0\), and without poles for \(\sigma>\delta\). If \(s=\delta+ib\), \(b\neq0\), were a pole, the finite-dimensional space \(\ker(1-\widehat{\mathcal L}_s^{n_0})\ne0\), which is \(\widehat{\mathcal L}_s\)-invariant, would contain an eigenvector of \(\widehat{\mathcal L}_s\) with an eigenvalue \(\zeta\), \(\zeta^{n_0}=1\), against Lemma 7.1.

*Near \(\delta\).* By Lemmas 3.2(c) and 3.3, \(\|L^nf-\nu(f)\|_{C^1}\le C\theta_3^n\|f\|_{C^1}\) with some admissible \(\theta_3<1\) (write \(L^n=L^{n'}L^{n''}\), \(n'=\lceil n/2\rceil\), and apply the derivative bound to \(L^{n''}f-\nu(f)\)). So \(L=1\otimes\nu+\mathcal Q\) with \((1\otimes\nu)\mathcal Q=\mathcal Q(1\otimes\nu)=0\) and spectral radius of \(\mathcal Q\) \(<1\), where \((1\otimes\nu)f=\nu(f)1\): 1 is an isolated simple eigenvalue of \(L\) with spectral projection \(1\otimes\nu\). By (Q4), for \(s\) near \(\delta\), \((1-\widehat{\mathcal L}_s)^{-1}=(1-\ell(s))^{-1}\Pi_s+(\text{holomorphic})\), with \(\ell\), \(\Pi\) holomorphic, \(\ell(\delta)=1\), \(\Pi_\delta=1\otimes\nu\), and \(\ell'(\delta)=\nu\bigl((\partial_s\widehat{\mathcal L}_s)_{s=\delta}1\bigr)=\nu\bigl(\sum_i\widehat J_{g_i,\delta}\log J_{g_i}\bigr)=-\nu(L\tau_0)=-\nu(\tau_0)\neq0\). So \(\delta\) is a simple pole with residue \(f\mapsto\nu(f)/\nu(\tau_0)\); conjugating with \(h_0\), the residue of \((1-\mathcal L_s)^{-1}\) is \(A\mapsto h_0\,\nu(A/h_0)/\nu(\tau_0)=h_0\,\mu(A)/\kappa_\ast\).

*Choice of \(a_1\).* The poles in \(\{|\sigma-\delta|\le a'/2,|b|\le b_0+\frac12\}\) are finite in number, and all except \(\delta\) have \(\sigma<\delta\). So a small \(a_1\) works; it depends only on \(\Gamma\). \(\square\)

**Lemma 7.3.** \(m^{BMS}(\Gamma\backslash G)=\kappa_\ast\). Hence \(m_q^{BMS}(\Gamma(q)\backslash G)=|G_q|\kappa_\ast\) for \((q,q_0)=1\).

*Proof.* The second claim follows from the first, since \(\Gamma(q)\backslash G\to\Gamma\backslash G\) has \([\Gamma:\Gamma(q)]=|G_q|\) sheets and \(m_q\) is the lift of \(m\). Work in \(\mathrm{PSL}_2(\mathbb R)\) with coordinates \((x,y,s)=(g^+,g^-,s(g))\); \(\tilde m^{BMS}\) lives on \(\{x\neq y\in\Lambda\}\). From \(c(\gamma g)=(c_\gamma x+d_\gamma)c(g)\), \(d(\gamma g)=(c_\gamma y+d_\gamma)d(g)\) we get \(s(\gamma g)=s(g)-\frac12\log J_\gamma(x)+\frac12\log J_\gamma(y)\).

Let \(\mathcal E=\{(x,y)\in\Lambda^2:\ x,y\text{ in different intervals }I_i\}\) and \(dm_2=|x-y|^{-2\delta}d\mu(x)d\mu(y)\) on \(\mathcal E\), a finite measure. For \((x,y)\in\mathcal E\), \(x\in I_i\), let \(\mathcal T(x,y)=(g_i^{-1}x,g_i^{-1}y)\). As \(g_i^{-1}x\in\Lambda\setminus I_{\bar\imath}\) and \(g_i^{-1}y\in g_i^{-1}(\Lambda\setminus I_i)=\Lambda\cap I_{\bar\imath}\), \(\mathcal T\) maps \(\mathcal E\) into itself. It is bijective; its inverse is \((x',y')\mapsto(g_{\bar k}x',g_{\bar k}y')\) for \(y'\in I_k\). By (0.3), (0.4) \(\mathcal T\) preserves \(m_2\).

Let \(\tilde{\mathcal T}\) be the map \((x,y,s)\mapsto g_i^{-1}(x,y,s)\), \(x\in I_i\), on \(\mathcal E\times\mathbb R\), i.e. \(\tilde{\mathcal T}(x,y,s)=(\mathcal T(x,y),s-\frac12\log J(x)+\frac12\log J(y))\) with \(J=J_{g_i^{-1}}\).

*Every \(\bar\Gamma\)-orbit in \(\{(x,y,s):x\ne y\in\Lambda\}\) meets \(\mathcal E\times\mathbb R\) in exactly one \(\tilde{\mathcal T}\)-orbit.* It meets \(\mathcal E\times\mathbb R\): take the longest \(w\) with \(x,y\in\Lambda_w\) (\(\Lambda_e=\Lambda\)) and apply \(w^{-1}\). Let \(p=(x,y,s)\in\mathcal E\times\mathbb R\) and \(\gamma=g_{i_1}\cdots g_{i_n}\) (reduced), \(n\ge1\), with \(\gamma p\in\mathcal E\times\mathbb R\). If neither \(x\) nor \(y\) were in \(I_{\bar\imath_n}\), then \(\gamma x,\gamma y\in I_{i_1}\), a contradiction. If \(x\in I_{\bar\imath_n}\), then \(g_{i_n}p=\tilde{\mathcal T}p\); if \(y\in I_{\bar\imath_n}\), then \(g_{i_n}p=\tilde{\mathcal T}^{-1}p\). By induction on \(n\), \(\gamma p=\tilde{\mathcal T}^kp\) for some \(k\in\mathbb Z\). As \(\bar\Gamma\) acts freely on \(\mathrm{PSL}_2(\mathbb R)\), a fundamental domain \(\mathcal F\) of \(\langle\tilde{\mathcal T}\rangle\) on \(\mathcal E\times\mathbb R\) is a fundamental domain of \(\bar\Gamma\) on \(\{(x,y,s):x\ne y\in\Lambda\}\). As \(-e\in\Gamma\), \(\mathcal F\) lifted to one sheet of \(G\to\mathrm{PSL}_2(\mathbb R)\) is a fundamental domain of \(\Gamma\) in \(\{g\in G:g^\pm\in\Lambda\}\). The density in (0.5) is the same on both sheets; so by (0.6) \(m^{BMS}(\Gamma\backslash G)\) is the mass of \(\mathcal F\) for \(m_2\otimes ds\) (there is no factor 2).

*A better coordinate.* Let \(\mathsf u(x,y)=\log|x-y|\), bounded on \(\mathcal E\). By (0.3) \(2\,\mathsf u\circ\mathcal T=2\mathsf u+\log J(x)+\log J(y)\), so \(-\frac12\log J(x)+\frac12\log J(y)=-\tau_0(x)+\mathsf u\circ\mathcal T-\mathsf u\). With \(\tilde s=s-\mathsf u(x,y)\) we get \(\tilde{\mathcal T}(x,y,\tilde s)=(\mathcal T(x,y),\tilde s-\tau_0(x))\). By (7.1) there is \(n\) such that \(\tau^{(n)}(x):=\sum_{k<n}\tau_0(\mathsf T^kx)\ge1\) on \(\Lambda\). Along an orbit of \(\tilde{\mathcal T}^n:(x,y,\tilde s)\mapsto(\mathcal T^n(x,y),\tilde s-\tau^{(n)}(x))\) the coordinate \(\tilde s\) decreases by at least 1 in each step, so exactly one point of the orbit lies in \(\{0\le\tilde s<\tau^{(n)}(x)\}\). This fundamental domain of \(\langle\tilde{\mathcal T}^n\rangle\) has mass \(\int\tau^{(n)}dm_2=n\int\tau_0(x)\,dm_2\). As \(\langle\tilde{\mathcal T}\rangle\) acts freely and \(\langle\tilde{\mathcal T}^n\rangle\) has index \(n\) in it, the mass for \(\langle\tilde{\mathcal T}\rangle\) is \(\int_{\mathcal E}\tau_0(x)\,dm_2=\int_\Lambda\tau_0h_0\,d\mu=\kappa_\ast\). \(\square\)

---

## 8. Dirichlet series

Let \((\rho,V),\vartheta\) be as in 3.1 and \(A,B\in C^1(I;V)\). Put
\[ \mathcal Z(s;A,B)=\sum_{n\ge1}Z_n(s),\qquad Z_n(s)=\sum_{w\in\mathcal W_n}\mathrm{sgn}(c_w)^\vartheta|c_w|^{-2s}\bigl\langle\rho(w)^{-1}A(w\infty),B(w^{-1}\infty)\bigr\rangle.\]
Recall \(w\infty,w^{-1}\infty\in I\). By Lemmas 2.1(b), 2.2, \(\sum_{\mathcal W_n}|c_w|^{-2\sigma}\le C_4(C_0\theta^n)^{\sigma-\delta}\) for \(\sigma>\delta\); so the series converges absolutely for \(\sigma>\delta\).

**Proposition 8.1.** There are admissible \(a_2\in(0,1]\), \(a_2<\delta\), and \(C\) such that:

**(T)** In case (T) of Corollary 6.4, \(\sum_nZ_n(s)\) converges locally uniformly in a neighbourhood of the strip \(|\sigma-\delta|\le a_2\); its sum \(\mathcal Z(s;A,B)\) is holomorphic there, and \(|\mathcal Z(s;A,B)|\le C(1+|b|)^{1/2}\|A\|_{C^1}\|B\|_{C^1}\) in the strip.

**(U)** In the untwisted case \(\mathcal Z(s;A,B)\) continues meromorphically to a neighbourhood of the strip \(|\sigma-\delta|\le a_2\); its only pole there is \(s=\delta\), at most simple, with residue \(\kappa_\ast^{-1}\,\mu(A)\,\overline{\mu(B)}\); and \(|\mathcal Z(s;A,B)|\le C(1+|b|)^{1/2}\|A\|_{C^1}\|B\|_{C^1}\) for \(|\sigma-\delta|\le a_2\), \(|s-\delta|\ge a_2\).

The same holds, with holomorphy resp. meromorphy in \(s\), if \(A=A_s\) and \(B=B_s\) are given for \(s\) in a neighbourhood of the strip and depend on \(s\) in the following way: \(A_s(\xi)\), \(\partial_\xi A_s(\xi)\), \(B_s(\eta)\), \(\partial_\eta B_s(\eta)\) are continuous in all variables, the first two are holomorphic in \(s\), and \(\langle v,B_s(\eta)\rangle\), \(\langle v,\partial_\eta B_s(\eta)\rangle\) are holomorphic in \(s\) for every \(v\in V\). The residue is then \(\kappa_\ast^{-1}\mu(A_\delta)\overline{\mu(B_\delta)}\).

*Proof.* *Telescoping.* For \(v\in\mathcal W_1\) let \(\beta_1(v)=B(v^{-1}\infty)\); for \(v\in\mathcal W_m\), \(m\ge2\), let \(\beta_m(v)=B(v^{-1}\infty)-B(v_-^{-1}\infty)\), where \(v_-\) consists of the last \(m-1\) letters of \(v=g_iv_-\). Since \(v^{-1}\infty=v_-^{-1}(g_{\bar\imath}\infty)\) with \(g_{\bar\imath}\infty\in I_{\bar\imath}\) in the admissible set of \(v_-^{-1}\) (as \(v\) is reduced), Lemma 2.1(d) gives
\[ |\beta_m(v)|\le C\theta^{m-1}\|B\|_{C^1}\qquad(m\ge1). \tag{8.1}\]
For \(w\in\mathcal W_n\), \(B(w^{-1}\infty)=\sum_{m=1}^n\beta_m(w_{(m)})\), \(w_{(m)}\) being the word of the last \(m\) letters of \(w\). Fix \(m\) and write \(w=w'v\), \(v=w_{(m)}\) with first letter \(j\), so \(w'\in\mathcal W_{n-m}\), \(w'\to j\). Then \(c_w=c_{w'}a_v+d_{w'}c_v=c_v(c_{w'}x+d_{w'})\) with \(x=v\infty\in I_j\). So \(|c_w|^{-2s}=|c_v|^{-2s}J_{w'}(x)^s\), \(\mathrm{sgn}(c_w)=\mathrm{sgn}(c_v)\varepsilon_{w'}(x)\), \(w\infty=w'x\), \(\rho(w)^{-1}=\rho(v)^{-1}\rho(w')^{-1}\). Summing over \(w'\) and comparing with (3.1),
\[ Z_n(s)=\sum_{m=1}^n\sum_{v\in\mathcal W_m}\mathrm{sgn}(c_v)^\vartheta|c_v|^{-2s}\bigl\langle\rho(v)^{-1}(\mathcal L_s^{n-m}A)(v\infty),\beta_m(v)\bigr\rangle. \tag{8.2}\]
By Lemmas 2.1(b),(c) and 2.2, for \(|\sigma-\delta|\le1\),
\[ \sum_{v\in\mathcal W_m}|c_v|^{-2\sigma}\le Ce^{C_1|\sigma-\delta|m}. \tag{8.3}\]

*(T).* Let \(0<a\le a_0\) with \(\varrho_2:=\max(\varrho,\theta e^{C_1a})<1\) and let \(|\sigma-\delta|\le a\). By (6.7), (8.1)–(8.3) \(|Z_n(s)|\le C(1+|b|)^{1/2}\|A\|_{C^1}\|B\|_{C^1}\sum_{m=1}^n\varrho^{n-m}(\theta e^{C_1a})^m\le C(1+|b|)^{1/2}n\varrho_2^n\|A\|_{C^1}\|B\|_{C^1}\). Each \(Z_n\) is a finite sum of functions holomorphic in \(s\). This gives (T) for every \(a_2<a\).

*(U).* For \(\sigma>\delta\), summing (8.2) over \(n\) (absolutely convergent), with \(\mathcal R_s=\sum_{k\ge0}\mathcal L_s^k=(1-\mathcal L_s)^{-1}\),
\[ \mathcal Z(s;A,B)=\sum_{m\ge1}\sum_{v\in\mathcal W_m}|c_v|^{-2s}(\mathcal R_sA)(v\infty)\,\overline{\beta_m(v)}. \tag{8.4}\]
Let \(a\le\min(a_0,a_1)\) with \(\theta e^{C_1a}<1\), and \(|\sigma-\delta|\le a\). For \(|b|\ge b_0\) the series \(\sum\mathcal L_s^kA\) converges uniformly and \(\|\mathcal R_sA\|_\infty\le C(1+|b|)^{1/2}\|A\|_{C^1}\) by (6.7)(U). For \(|b|\le b_0\) Proposition 7.2 applies: \(\mathcal R_s\), continued as \((1-\mathcal L_s)^{-1}\), is holomorphic for \(s\neq\delta\), and \(\mathcal R_sA=\kappa_\ast^{-1}(s-\delta)^{-1}\mu(A)h_0+O(\|A\|_{C^1})\). Proposition 7.2 holds in a neighbourhood of its rectangle, so for some \(\varepsilon'>0\) both descriptions apply in the two rectangles \(|\sigma-\delta|<a\), \(b_0<|b|<b_0+\varepsilon'\). They agree there for \(\sigma>\delta\), hence everywhere there by the identity theorem; so \(\mathcal R_sA\) is one meromorphic function in \(|\sigma-\delta|<a\). By (8.1), (8.3) the series (8.4) converges locally uniformly in \(s\ne\delta\), and after multiplication by \(s-\delta\) also near \(\delta\). This gives the continuation and the bound, for every \(a_2<a\). The residue at \(\delta\) is
\[ \kappa_\ast^{-1}\mu(A)\sum_{m\ge1}\sum_{v\in\mathcal W_m}|c_v|^{-2\delta}h_0(v\infty)\overline{\beta_m(v)}.\]
Let \(j\) be the first letter of \(v\). As \(c_{v^{-1}}=-c_v\) and \((v^{-1})^{-1}\infty=v\infty\in I_j\), (2.1) and (0.4) give
\[ |c_v|^{-2\delta}h_0(v\infty)=\int_{\Lambda\setminus I_j}|c_v|^{-2\delta}|\xi-v\infty|^{-2\delta}d\mu(\xi)=\int_{\Lambda\setminus I_j}J_{v^{-1}}^\delta d\mu=\mu(\Lambda_{v^{-1}}),\]
because the last letter of \(v^{-1}\) is \(\bar\jmath\). Let \(S_m=\sum_{p\in\mathcal W_m}\mu(\Lambda_p)\overline{B(p\infty)}\), \(S_0=0\). For \(v=g_iv_-\) the words \(v^{-1}=v_-^{-1}g_{\bar\imath}\) run, for fixed \(v_-\), through the one-letter extensions of \(v_-^{-1}\); so \(\sum_{v\in\mathcal W_m}\mu(\Lambda_{v^{-1}})\overline{\beta_m(v)}=S_m-S_{m-1}\) by Lemma 2.2. The double sum equals \(\lim S_m=\int_\Lambda\overline B\,d\mu\), since \(p\infty\) and \(\Lambda_p\) lie in one interval \(I_i\) and \(|p\infty-\xi|\le C\theta^m\) for \(\xi\in\Lambda_p\).

*Dependence of \(A,B\) on \(s\).* By Cauchy's formula and joint continuity, \(s\mapsto A_s\in C^1(I;V)\) is holomorphic, hence so are \(\mathcal L_s^kA_s\), and \(\mathcal R_sA_s\) for \(s\ne\delta\). The estimates are uniform for \(s\) in compact sets, each term of (8.2), (8.4) is holomorphic (after multiplication by \(s-\delta\) near \(\delta\) in case (U)), and the sums converge locally uniformly. \(\square\)

---

## 9. Unfolding

Let \((q,q_0)=1\), so \(\pi_q(\Gamma)=G_q\). Let \(\psi_1,\psi_2\) and \(Q\) be as in the Theorem; we regard \(\psi_i\) as left \(\Gamma(q)\)-invariant functions on \(G\).

### 9.1 Vector-valued functions

Fix \(\chi\in C_c^\infty(G)\), \(\chi\ge0\), with \(\sum_{\gamma\in\Gamma}\chi(\gamma g)=1\) whenever \(\Gamma g\in Q\) (take \(f\in C_c^\infty(G)\), \(f\ge0\), such that \(\bar f(g)=\sum_{\gamma\in\Gamma}f(\gamma g)\) is positive over \(Q\), and \(\chi=f\zeta/\bar f\), where \(\zeta\in C_c^\infty(\Gamma\backslash G)\) equals 1 on \(Q\) and has support in \(\{\bar f>0\}\)); it depends only on \(\Gamma\) and \(Q\). Let \(\mathcal K=\mathrm{supp}\,\chi\cup(-\mathrm{supp}\,\chi)\), a compact set. For \(\mathsf g\in G_q\) choose \(\gamma_{\mathsf g}\in\Gamma\) with \(\pi_q(\gamma_{\mathsf g})=\mathsf g\) and let
\[ \Phi_i(g)(\mathsf g)=\chi(g)\psi_i(\gamma_{\mathsf g}^{-1}g),\qquad \Phi_i\in C_c^1(G;\ell^2(G_q)). \tag{9.1}\]
This does not depend on the choice of \(\gamma_{\mathsf g}\), because \(\psi_i\) is \(\Gamma(q)\)-invariant. For \(\gamma\in\Gamma\) write \(\lambda(\gamma)=\lambda(\pi_q(\gamma))\).

**Lemma 9.1.** (a) \(\int_{\Gamma(q)\backslash G}\psi_1(ga_t)\psi_2(g)dg=\sum_{\gamma\in\Gamma}\int_G\langle\lambda(\gamma)^{-1}\Phi_1(\gamma ga_t),\Phi_2(g)\rangle dg\).
(b) \(m_q^{BR}(\psi_1)=\sum_{\mathsf g}\tilde m^{BR}(\Phi_1(\cdot)(\mathsf g))\) and \(m_q^{BR_\ast}(\psi_2)=\sum_{\mathsf g}\tilde m^{BR_\ast}(\Phi_2(\cdot)(\mathsf g))\).
(c) \(\|\Phi_i\|_{C^1}\le C_Q|G_q|^{1/2}\|\psi_i\|_{C^1}\).

*Proof.* Let \(g\in G\). As \(\psi_2\) vanishes unless \(\Gamma g\in Q\), \(\psi_2(g)=\sum_{\gamma\in\Gamma}\chi(\gamma g)\psi_2(g)\). Write \(\gamma=\gamma_{\mathsf g}\gamma'\), \(\gamma'\in\Gamma(q)\): \(\chi(\gamma_{\mathsf g}\gamma'g)\psi_2(g)=\chi(\gamma_{\mathsf g}\gamma'g)\psi_2(\gamma'g)=\Phi_2(\gamma_{\mathsf g}\gamma'g)(\mathsf g)\). So \(\psi_2(g)=\sum_{\mathsf g}\sum_{\gamma'\in\Gamma(q)}\Phi_2(\gamma_{\mathsf g}\gamma'g)(\mathsf g)\). With (0.6) and the left invariance of the measures under \(\Gamma\), \(\int\psi_2f\,dm_q=\sum_{\mathsf g}\int_G\Phi_2(g)(\mathsf g)f(\gamma_{\mathsf g}^{-1}g)\,d\tilde m(g)\) for \(\Gamma(q)\)-invariant continuous \(f\) and each of the four measures. The case \(f=1\) (and the same for \(\psi_1\)) is (b). For (a) take \(f(g)=\psi_1(ga_t)\) and \(m=\)Haar, and use
\[\psi_1(\gamma_{\mathsf g}^{-1}g)=\sum_{\gamma\in\Gamma}\chi(\gamma g)\psi_1\bigl((\gamma\gamma_{\mathsf g})^{-1}\gamma g\bigr)=\sum_{\gamma\in\Gamma}\Phi_1(\gamma g)(\pi_q(\gamma)\mathsf g)=\sum_{\gamma\in\Gamma}\bigl(\lambda(\gamma)^{-1}\Phi_1(\gamma g)\bigr)(\mathsf g).\]
(For fixed \(t\) only finitely many \(\gamma\) contribute.) (c) is clear from (9.1), since left translations do not change \(C^1\) norms. \(\square\)

### 9.2 Splitting; odd functions

Let \(V\) be one of \(\mathbb C1,V_0,V_1\) in (4.1), \(\vartheta=0\) for \(\mathbb C1,V_0\) and \(\vartheta=1\) for \(V_1\), and let \(\Phi_i^V\) be the orthogonal projection of \(\Phi_i\) to \(V\). The integral in Lemma 9.1(a) is the sum of the three expressions \(\mathcal I_V(t)\) formed with \(\Phi_1^V,\Phi_2^V\). If \(\psi_i\) is odd, \(\psi_i(-g)=-\psi_i(g)\), then \(\Phi_i(g)(-\mathsf g)=-\Phi_i(g)(\mathsf g)\), so \(\Phi_i\) takes values in \(V_1\); if \(\psi_i\) is even, \(\Phi_i\) takes values in \(\mathbb C1\oplus V_0\). A general \(\psi_i\) has both parts; nothing has to be assumed.

Since \(\Gamma=F\times\{\pm e\}\) and \(\lambda(-e)=(-1)^\vartheta\) on \(V\), with
\[ \Phi_1^\sharp(g)=\Phi_1^V(g)+(-1)^\vartheta\Phi_1^V(-g),\qquad \Phi_1^\sharp(-g)=(-1)^\vartheta\Phi_1^\sharp(g), \tag{9.2}\]
we have
\[ \mathcal I_V(t)=\sum_{w\in F}F_t(w),\qquad F_t(w)=\int_G\langle\lambda(w)^{-1}\Phi_1^\sharp(wga_t),\Phi_2^V(g)\rangle\,dg. \tag{9.3}\]

### 9.3 The integrals \(F_t(w)\)

**Lemma 9.2.** There are \(t_Q\ge1\), \(c_Q\in(0,1)\), \(C_Q\ge1\), depending only on \(\Gamma\) and \(\mathcal K\), such that: if \(t\ge t_Q\), \(w\in F\), \(g\in\mathcal K\) and \(k=wga_t\in\mathcal K\), then \(w\ne e\), \(|c(g)|\ge c_Q\), \(|d(k)|\ge c_Q\) and \(C_Q^{-1}e^{t/2}\le|c_w|\le C_Qe^{t/2}\). Moreover \(|c(g)|\ge c_Q\) for \(g\in\mathcal K\) with \(g^+\in\Lambda\), and \(|d(k)|\ge c_Q\) for \(k\in\mathcal K\) with \(k^-\in\Lambda\).

*Proof.* The last sentence holds by compactness, since \(\infty\notin\Lambda\). Let \(\|\cdot\|\) be the maximum norm of the entries. For \(w\ne e\): \(a_w=c_w\cdot w\infty\), \(d_w=-c_w\cdot w^{-1}\infty\), \(b_w=(a_wd_w-1)/c_w\), \(w^{\pm1}\infty\in I\) and \(|c_w|^2\ge C_0^{-1}\); so \(|c_w|\le\|w\|\le C|c_w|\). From \(w=ka_{-t}g^{-1}\) and \(a_{-t}=k^{-1}wg\) we get \(C_Q^{-1}e^{t/2}\le\|w\|\le C_Qe^{t/2}\). So \(w\ne e\) for \(t\ge t_Q\), and \(|c_w|\) is as claimed. Finally \(c_w=c(k)d(g)e^{-t/2}-d(k)c(g)e^{t/2}\), so \(|d(k)||c(g)|\ge C_Q^{-1}-C_Qe^{-t}\), while \(|d(k)|,|c(g)|\le C_Q\). \(\square\)

Let \(\chi_\ast\in C^\infty(\mathbb R)\) be even, \(0\le\chi_\ast\le1\), \(\chi_\ast(u)=0\) for \(|u|\le c_Q/2\), \(\chi_\ast(u)=1\) for \(|u|\ge c_Q\). In the charts (0.7) let
\[ \Psi_2(x,c,d)=\chi_\ast(c)\Phi_2^V(g_{x,c,d}),\qquad \Psi_1[y,c,d]=\chi_\ast(d)\Phi_1^\sharp(g^{[y,c,d]}),\]
extended by 0. As \(\mathcal K\) is compact, these are \(C^1\) functions on \(\mathbb R^3\) with supports in \(\{|x|,|d|\le C_Q,\ c_Q/2\le|c|\le C_Q\}\) resp. \(\{|y|,|c|\le C_Q,\ c_Q/2\le|d|\le C_Q\}\), and \(\|\Psi_i\|_{C^1(\mathbb R^3)}\le C_Q\|\Phi_i^V\|_{C^1}\). As \(-g^{[y,c,d]}=g^{[y,-c,-d]}\), (9.2) gives \(\Psi_1[y,-c,-d]=(-1)^\vartheta\Psi_1[y,c,d]\). Put
\[ P(\xi,D)=\int_{\mathbb R}\Psi_1[\xi,u,D]\,du,\quad R(\eta,c)=\int_{\mathbb R}\Psi_2(\eta,c,d)\,dd,\quad R^\sharp(\eta,c)=(-1)^\vartheta R(\eta,c)+R(\eta,-c)\ (c>0). \tag{9.4}\]
So \(P,R\in C_c^1(\mathbb R^2;V)\), \(P(\xi,D)=0\) unless \(c_Q/2\le|D|\le C_Q\), \(R(\eta,c)=0\) unless \(c_Q/2\le|c|\le C_Q\), and
\[ \|P\|_{C^1}\le C_Q\|\Phi_1^V\|_{C^1},\quad\|R\|_{C^1}\le C_Q\|\Phi_2^V\|_{C^1},\quad P(\xi,-D)=(-1)^\vartheta P(\xi,D). \tag{9.5}\]

**Proposition 9.3.** For \(t\ge t_Q\),
\[ \mathcal I_V(t)=\frac2{\pi^2}\sum_{w\in F\setminus e}\frac{\mathrm{sgn}(c_w)^\vartheta}{|c_w|e^{t/2}}\int_0^\infty\Bigl\langle\lambda(w)^{-1}P\bigl(w\infty,\tfrac{|c_w|}{e^{t/2}c}\bigr),R^\sharp(w^{-1}\infty,c)\Bigr\rangle\frac{dc}c+O_Q\bigl((1+t)e^{(\delta-2)t}\|\Phi_1^V\|_{C^1}\|\Phi_2^V\|_{C^1}\bigr).\]

*Proof.* By Lemma 9.2, \(F_t(e)=0\), and for \(w\neq e\) the factors \(\chi_\ast(c(g))\), \(\chi_\ast(d(k))\), \(k=wga_t\), may be inserted into (9.3) without changing it. By (0.8), with \(g=g_{x,c,d}\),
\[ F_t(w)=\tfrac2{\pi^2}\int_{\mathbb R^3}\bigl\langle\lambda(w)^{-1}\Psi_1[k^-,c(k),d(k)],\Psi_2(x,c,d)\bigr\rangle\,dx\,dc\,dd.\]
The second row of \(wg\) is \(\bigl((c_wx+d_w)c,\ (c_wx+d_w)d-c_w/c\bigr)\). So, writing \(u=c(k)\),
\[ u=(c_wx+d_w)c\,e^{t/2},\qquad d(k)=e^{-t}\frac{ud}c-e^{-t/2}\frac{c_w}c,\qquad k^-=w\infty-\frac{e^{-t/2}d}{c_wd(k)}; \tag{9.6}\]
the last identity holds because \(w\infty-w(b/d)=\frac{d}{c_w(c_wb+d_wd)}\) for \(g=(a,b;c,d)\) and \(c_wb+d_wd=e^{t/2}d(k)\). As \(c_wx+d_w=c_w(x-w^{-1}\infty)\), we may replace the variable \(x\) by \(u\): \(x=w^{-1}\infty+\frac u{c_wce^{t/2}}\), \(dx=\frac{du}{|c_w||c|e^{t/2}}\). Hence
\[ F_t(w)=\frac2{\pi^2}\frac1{|c_w|e^{t/2}}\int_{\mathbb R^3}\bigl\langle\lambda(w)^{-1}\Psi_1[k^-,u,d(k)],\Psi_2(x,c,d)\bigr\rangle\,du\,\frac{dc}{|c|}\,dd. \tag{9.7}\]
Put \(D=-e^{-t/2}c_w/c\). There is \(C_Q'\) such that both \(F_t(w)\) (Lemma 9.2) and the function \(\Psi_1[w\infty,u,D]\otimes\Psi_2(w^{-1}\infty,c,d)\) (supports) vanish unless \(C_Q'^{-1}\le|c_w|e^{-t/2}\le C_Q'\). For such \(w\) consider the region \(|u|,|d|\le C_Q\), \(c_Q/2\le|c|\le C_Q\), outside of which both integrands vanish. There \(|x-w^{-1}\infty|\le C_Qe^{-t}\) and \(|d(k)-D|\le C_Qe^{-t}\). If \(|d(k)|\ge c_Q/2\), then also \(|k^--w\infty|\le C_Qe^{-t}\); if \(|d(k)|<c_Q/2\), then \(\Psi_1[k^-,u,d(k)]=0=\Psi_1[w\infty,u,d(k)]\). In both cases \(|\Psi_1[k^-,u,d(k)]-\Psi_1[w\infty,u,D]|\le C_Qe^{-t}\|\Psi_1\|_{C^1}\). So
\[ F_t(w)=\frac2{\pi^2}\frac1{|c_w|e^{t/2}}\Bigl[\int_{\mathbb R}\bigl\langle\lambda(w)^{-1}P(w\infty,-e^{-t/2}c_w/c),R(w^{-1}\infty,c)\bigr\rangle\frac{dc}{|c|}+O_Q\bigl(e^{-t}\|\Phi_1^V\|_{C^1}\|\Phi_2^V\|_{C^1}\bigr)\Bigr]. \tag{9.8}\]
By Lemma 2.2 there are at most \(C_Q(1+t)e^{\delta t}\) words with \(C_Q'^{-1}\le|c_w|e^{-t/2}\le C_Q'\), and for them \((|c_w|e^{t/2})^{-1}\le C_Qe^{-t}\); this gives the error term.

*Signs.* Let \(X=e^{-t/2}|c_w|\), \(\varsigma_w=\mathrm{sgn}(c_w)\). By (9.5) \(P(\xi,\varsigma_wD')=\varsigma_w^\vartheta P(\xi,D')\). For \(c>0\) the integrand contains \(P(w\infty,-\varsigma_wX/c)=(-1)^\vartheta\varsigma_w^\vartheta P(w\infty,X/c)\); for \(c=-c'<0\) it contains \(P(w\infty,\varsigma_wX/c')=\varsigma_w^\vartheta P(w\infty,X/c')\). So the integral over \(\mathbb R\) equals \(\varsigma_w^\vartheta\int_0^\infty\langle\lambda(w)^{-1}P(w\infty,X/c),R^\sharp(w^{-1}\infty,c)\rangle\frac{dc}c\). \(\square\)

---

## 10. End of the proof

Let \(t\ge t_Q\), \(V\in\{\mathbb C1,V_0,V_1\}\), and abbreviate \(\mathcal N=\|\Phi_1^V\|_{C^1}\|\Phi_2^V\|_{C^1}\).

### 10.1 Mollification and Mellin inversion

Let \(\phi\in C_c^\infty((-1,1))\), \(\phi\ge0\), \(\int\phi=1\), and for \(0<\varepsilon\le\varepsilon_Q:=c_Q/8\) let \(P_\varepsilon(\xi,D)=\int P(\xi,D-\varepsilon u)\phi(u)du\). Only the variable \(D\) is mollified. Then \(P_\varepsilon(\xi,D)=0\) unless \(c_Q/4\le|D|\le C_Q\), and
\[ |P_\varepsilon-P|\le\varepsilon\|P\|_{C^1},\qquad |\partial_D^kP_\varepsilon|+|\partial_D^k\partial_\xi P_\varepsilon|\le C\varepsilon^{-k}\|P\|_{C^1}\quad(k=0,1,2). \tag{10.1}\]
Let \(S_t\) be the main sum in Proposition 9.3 (with the factor \(2/\pi^2\)) with \(P\) replaced by \(P_\varepsilon\). Only \(w\) with \(|c_w|\asymp_Qe^{t/2}\) contribute, so by Lemma 2.2
\[ \mathcal I_V(t)=S_t+O_Q\bigl((1+t)(e^{(\delta-2)t}+\varepsilon e^{(\delta-1)t})\mathcal N\bigr). \tag{10.2}\]
For \(s\in\mathbb C\), \(\xi,\eta\in I\) let
\[ A_s(\xi)=\int_0^\infty P_\varepsilon(\xi,D)D^{2s-2}dD,\qquad B_s(\eta)=\int_0^\infty R^\sharp(\eta,c)c^{2\bar s-2}dc.\]
\(A_s\) is entire in \(s\), and so is \(\langle v,B_s\rangle\) for every \(v\in V\); the same holds for the first derivatives in \(\xi,\eta\). So \(A_s,B_s\) are admitted in Proposition 8.1. For \(|\sigma-\delta|\le1\)
\[ \|A_s\|_{C^1}\le C_Q\,\varepsilon^{-2}(1+|b|)^{-2}\|P\|_{C^1},\qquad \|B_s\|_{C^1}\le C_Q\|R\|_{C^1}. \tag{10.3}\]
(For \(|b|\ge1\) integrate by parts twice in \(D\), which produces the factor \(1/((2s-1)2s)\); for \(|b|\le1\) estimate trivially.)

Mellin inversion for \(D\mapsto D^{-1}P_\varepsilon(\xi,D)\) on \((0,\infty)\), whose Mellin transform at \(2s\) is \(A_s(\xi)\), gives \(D^{-1}P_\varepsilon(\xi,D)=\frac1{\pi i}\int_{(\sigma)}A_s(\xi)D^{-2s}ds\). With \(D=X/c\), \(X=e^{-t/2}|c_w|\), we get for every unitary \(T\) on \(V\)
\[ X^{-1}\int_0^\infty\langle TP_\varepsilon(\xi,X/c),R^\sharp(\eta,c)\rangle\frac{dc}c=\int_0^\infty\Bigl\langle T\tfrac cXP_\varepsilon(\xi,\tfrac Xc),R^\sharp(\eta,c)\Bigr\rangle\frac{dc}{c^2}=\frac1{\pi i}\int_{(\sigma)}X^{-2s}\langle TA_s(\xi),B_s(\eta)\rangle ds. \tag{10.4}\]
As \((|c_w|e^{t/2})^{-1}=e^{-t}X^{-1}\) and \(X^{-2s}=e^{st}|c_w|^{-2s}\), summing over \(w\ne e\) on the line \(\sigma=\delta+a_2\) (absolutely convergent by (10.3) and Section 8),
\[ S_t=\frac2{\pi^2}\,e^{-t}\,\frac1{\pi i}\int_{(\delta+a_2)}e^{st}\,\mathcal Z(s;A_s,B_s)\,ds. \tag{10.5}\]
Here \(\mathcal Z\) is formed with \(\rho=\lambda|_V\) and the parity \(\vartheta\) of \(V\): case (T) for \(V=V_0,V_1\) by 4.1, and the untwisted case (U) for \(V=\mathbb C1\).

### 10.2 Shifting the contour

By Proposition 8.1 and (10.3), \(|\mathcal Z(s;A_s,B_s)|\le C_Q\varepsilon^{-2}(1+|b|)^{-3/2}\mathcal N\) for \(|\sigma-\delta|\le a_2\), \(|s-\delta|\ge a_2\). So we may move the line of integration to \(\sigma=\delta-a_2\), and
\[ S_t=\mathcal M_V+O_Q\bigl(\varepsilon^{-2}e^{(\delta-a_2-1)t}\mathcal N\bigr), \tag{10.6}\]
where \(\mathcal M_V=0\) for \(V=V_0,V_1\), and for \(V=\mathbb C1\) the pole at \(s=\delta\) gives
\[ \mathcal M_{\mathbb C1}=\frac2{\pi^2}e^{-t}\cdot2e^{\delta t}\cdot\frac{\langle\mu(A_\delta),\mu(B_\delta)\rangle}{\kappa_\ast}=\frac4{\pi^2\kappa_\ast}e^{(\delta-1)t}\langle\mu(A_\delta),\mu(B_\delta)\rangle.\]

### 10.3 The main term

Let \(V=\mathbb C1\) and identify it with \(\mathbb C\) by the unit vector \(|G_q|^{-1/2}1\); then \(\Phi_i^V\) becomes the real function \(\bar\Phi_i=|G_q|^{-1/2}\sum_{\mathsf g}\Phi_i(\cdot)(\mathsf g)\), and \(\vartheta=0\). By (9.4), (9.2), \(-g^{[\xi,u,D]}=g^{[\xi,-u,-D]}\) and (0.8),
\[ \int_\Lambda\int_0^\infty P(\xi,D)D^{2\delta-2}dD\,d\mu(\xi)=\int_\Lambda\int_{\mathbb R}\int_{\mathbb R}\chi_\ast(D)\bar\Phi_1(g^{[\xi,u,D]})|D|^{2\delta-2}du\,dD\,d\mu(\xi)=\frac\pi2\,\tilde m^{BR}(\bar\Phi_1);\]
here \(\chi_\ast(D)\) can be dropped by the last sentence of Lemma 9.2. In the same way \(\mu(B_\delta)=\int_\Lambda\int_{\mathbb R\setminus0}R(\eta,c)|c|^{2\delta-2}dc\,d\mu(\eta)=\frac\pi2\tilde m^{BR_\ast}(\bar\Phi_2)\). By (10.1) \(\mu(A_\delta)\) differs from the first integral by \(O_Q(\varepsilon\|P\|_{C^1})\). With Lemma 9.1(b) and Lemma 7.3,
\[ \begin{aligned}\mathcal M_{\mathbb C1}&=e^{(\delta-1)t}\Bigl[\frac{\tilde m^{BR}(\bar\Phi_1)\tilde m^{BR_\ast}(\bar\Phi_2)}{\kappa_\ast}+O_Q(\varepsilon\mathcal N)\Bigr]=e^{(\delta-1)t}\Bigl[\frac{m_q^{BR}(\psi_1)m_q^{BR_\ast}(\psi_2)}{|G_q|\kappa_\ast}+O_Q(\varepsilon\mathcal N)\Bigr]\\&=e^{(\delta-1)t}\Bigl[\frac{m_q^{BR}(\psi_1)\,m_q^{BR_\ast}(\psi_2)}{m_q^{BMS}(\Gamma(q)\backslash G)}+O_Q(\varepsilon\mathcal N)\Bigr].\end{aligned} \tag{10.7}\]

### 10.4 Conclusion

Add the three components. By Lemma 9.1(c) \(\mathcal N\le C_Q|G_q|\|\psi_1\|_{C^1}\|\psi_2\|_{C^1}\). From (10.2), (10.6), (10.7), for \(t\ge t_Q\) the left side of (0.1) is at most
\[ C_Q|G_q|\|\psi_1\|_{C^1}\|\psi_2\|_{C^1}\bigl[(1+t)e^{-t}+(1+t)\varepsilon+\varepsilon^{-2}e^{-a_2t}\bigr].\]
Take \(\varepsilon=\varepsilon_Qe^{-a_2t/3}\). As \(a_2\le1\), the bracket is \(\le C_Q(1+t)e^{-a_2t/3}\le C_Qe^{-a_2t/4}\). For \(0\le t\le t_Q\) both terms on the left of (0.1) are \(\le C_Q|G_q|\|\psi_1\|_\infty\|\psi_2\|_\infty\), because \(m_q(\{\text{preimage of }Q\})=|G_q|\,m(Q)\) for each of the measures and \(m_q^{BMS}(\Gamma(q)\backslash G)=|G_q|\kappa_\ast\). So (0.1) holds for all \(t\ge0\) with \(\eta=a_2/4\), which is admissible. **This proves the Theorem, with \(C=3\).** \(\blacksquare\)

---

## 11. The requested points, one by one

**Constants.** Each constant depends only on earlier ones in this list. Constants that occur in one proof only (such as \(c_5,c_6,n_3\) in Lemma 3.3 or \(\theta_3,a',n_0\) in Proposition 7.2) are not listed; they are admissible.

| constants | place | depend on |
|---|---|---|
| \(d_0,d_1,R_0,\theta,C_0,C_1,C_2,C_3,C_4,C_A,c_A,H_+,\theta_2,C_5\) | Sections 2, 3 | \(\Gamma\) (Schottky data, \(\mu\)) |
| \(\kappa_0(S),q_0(S)\) for the finitely many sets \(S_{\mathcal V_{a,j}}\) | Lemmas 4.2, 4.4 | \(\Gamma\), through [BV, Theorem 1] |
| \(K,\eta_0,q_0\) | (4.3) | \(\Gamma\) |
| \(E,\epsilon_1,\omega,\epsilon_2,\varsigma_0,N,\varsigma,b_0,\eta_1\) | Section 6 | \(\Gamma\) |
| \(E_1,N_1\) | Section 5 | \(\Gamma\) (through \(b_0\), which is fixed in Section 6 without using Section 5) |
| \(a_0,\varrho\); \(a_1,\kappa_\ast\); \(a_2\); \(\eta=a_2/4\) | Sections 5–8, 10 | \(\Gamma\) |
| \(t_Q,c_Q,C_Q\); \(\varepsilon_Q\); \(c_Q'\) | Sections 9, 10, 12 | \(\Gamma\) and \(Q\) |

Apart from exact identities (\([\Gamma:\Gamma(q)]=|G_q|\), \(m_q^{BMS}(\Gamma(q)\backslash G)=|G_q|\kappa_\ast\), \(m_q(\text{preimage of }Q)=|G_q|\,m(Q)\), the decomposition (4.1), Lemma 9.1(a),(b), and the unit vector \(|G_q|^{-1/2}1\) in 10.3) the modulus \(q\) enters in two places only: in the condition \((q,q_0)=1\), used in Lemma 4.3 and for \(\pi_q(\Gamma)=G_q\); and in \(\|\Phi_1\|_{C^1}\|\Phi_2\|_{C^1}\le C_Q|G_q|\|\psi_1\|_{C^1}\|\psi_2\|_{C^1}\), where \(|G_q|\le q^3\). All operator bounds are for Hilbert-space valued functions with constants independent of the dimension. No step requires \(t\ge C\log q\).

**Odd functions.** They are the component \(V_1\) of (4.1). On it \(-e\) acts by \(-1\), so the sum over \(\Gamma=F\times\{\pm e\}\) reduces to \(F\) at the price of the sign cocycle \(\varepsilon_w(x)=\mathrm{sgn}(c_wx+d_w)\), and the factor \(\mathrm{sgn}(c_w)\) in the Dirichlet series. The transfer operators carry this cocycle (\(\vartheta=1\)) from the start. In Section 5 it only changes the phases \(\kappa(v)\), and Lemma 4.3 allows arbitrary phases; in Section 6 it is locally constant and unitary. There is no main term from \(V_1\), in accordance with \(m_q^{BR}(\psi)=m_q^{BR_\ast}(\psi)=0\) for odd \(\psi\).

**BMS form and Haar form.** There is no passage from one to the other: Section 9 computes the unfolded integrals for Haar measure itself, and the main term appears directly as a product of a BR and a BR\(_\ast\) integral. So no constant has to be controlled in such a passage. The same computation for the BMS measure is in Section 12.

**Frequencies.** The split is at the admissible constant \(b_0\ge1\) instead of 1. For \(|b|\le b_0\), in particular for \(|b|\le1\): Proposition 5.1 for the non-trivial representations (it holds for any fixed \(b_0\)), Proposition 7.2 for the trivial one. For \(|b|\ge b_0\): Proposition 6.1 for all representations, the trivial one included. For \(1\le|b|\le b_0\) the first group of statements applies.

**Representation theory of \(\mathrm{SL}_2(\mathbb Z/q\mathbb Z)\).** For arbitrary \(q\) prime to 6 only this is used: the group is perfect, so its non-trivial irreducible representations have dimension \(\ge2\) (Lemma 4.1); the regular representation contains every irreducible one, the trivial one once; Schur's lemma. New vectors, the levels \(q'\mid q\), the Chinese remainder theorem and lower bounds for dimensions are not needed, because the gap in Lemma 4.3 holds for each non-trivial irreducible representation, whatever its level, and is applied to the operators themselves.

---

## 12. The BMS form (complement; not used above)

**Proposition 12.1.** With the same \(\eta,q_0\) and under the same assumptions,
\[\Bigl|\int_{\Gamma(q)\backslash G}\psi_1(ga_t)\psi_2(g)\,dm_q^{BMS}(g)-\frac{m_q^{BMS}(\psi_1)m_q^{BMS}(\psi_2)}{m_q^{BMS}(\Gamma(q)\backslash G)}\Bigr|\le C_Q|G_q|\|\psi_1\|_{C^1}\|\psi_2\|_{C^1}e^{-\eta t}.\]

*Proof.* Sections 1–8, 9.1, 9.2 and Lemma 9.2 are unchanged (\(\tilde m^{BMS}\) replaces \(dg\) in (9.3)); in particular \(F_t(e)=0\) for \(t\ge t_Q\). At fixed \(x=g^+\), \(y=g^-\) we have \(ds=2\,dc/|c|=2\,dd/|d|\), so \(d\tilde m^{BMS}=2|x-y|^{-2\delta}d\mu(x)d\mu(y)\frac{dc}{|c|}\) on \(G\). Let \(t\ge t_Q\), \(w\ne e\), and put \(\xi=w\infty\), \(\eta=w^{-1}\infty\), \(D=-e^{-t/2}c_w/c\), \(k=wga_t\). Use the variable \(x'=k^+=wx\in\Lambda\); by (0.4), (2.1) \(d\mu(x)=|c_w|^{-2\delta}|x'-\xi|^{-2\delta}d\mu(x')\). So
\[ F_t(w)=2|c_w|^{-2\delta}\int_\Lambda\int_\Lambda\int_{\mathbb R}\frac{\bigl\langle\lambda(w)^{-1}\Phi_1^\sharp(k),\Phi_2^V(g)\bigr\rangle}{|x'-\xi|^{2\delta}|x-y|^{2\delta}}\,\frac{dc}{|c|}\,d\mu(y)\,d\mu(x'),\qquad g=g_{x,\,c,\,1/(c(x-y))}. \tag{12.1}\]
We compare the integrand with
\[ \chi_\ast(D)\chi_\ast(c)\frac{\bigl\langle\lambda(w)^{-1}\Phi_1^\sharp(k_0),\Phi_2^V(g_0)\bigr\rangle}{|x'-\xi|^{2\delta}|\eta-y|^{2\delta}},\qquad k_0=g^{[\xi,\,1/(D(x'-\xi)),\,D]},\quad g_0=g_{\eta,\,c,\,1/(c(\eta-y))}. \tag{12.2}\]
Let \(c_Q'=\inf\{|g^+-g^-|:g\in\mathcal K\}\), which is positive by (0.2). By (2.1)
\[ |x-\eta|=\frac{|c_w|^{-2}}{|x'-\xi|},\qquad |k^--\xi|=\frac{|c_w|^{-2}}{|y-\eta|},\qquad d(k)=e^{-t/2}c_w(y-\eta)\,d(g)=D\,\frac{y-\eta}{y-x},\quad d(k)-D=D\,\frac{x-\eta}{y-x}.\]

*Where (12.2) is \(\ne0\):* \(|x'-\xi|\ge c_Q'\), \(|\eta-y|\ge c_Q'\) and \(|c|,|D|\in[c_Q/2,C_Q]\). So \(C_Q^{-1}\le|c_w|e^{-t/2}\le C_Q\), and \(x-\eta\), \(k^--\xi\) are \(O_Q(e^{-t})\). After increasing \(t_Q\) we get \(|x-y|\ge c_Q'/2\), \(|x'-k^-|\ge c_Q'/2\), and \(d(k)-D=O_Q(e^{-t})\).

*Where the integrand of (12.1) is \(\ne0\):* \(g,k\in\mathcal K\), so \(|x-y|\ge c_Q'\), \(|x'-k^-|\ge c_Q'\), and Lemma 9.2 gives \(|c|,|d(k)|\ge c_Q\) and \(C_Q^{-1}\le|c_w|e^{-t/2}\le C_Q\). By (9.6) \(k^--\xi=O_Q(e^{-t})\); so \(|x'-\xi|\ge c_Q'/2\) (after increasing \(t_Q\)), hence \(x-\eta=O_Q(e^{-t})\), \(|\eta-y|\ge c_Q'/2\) and \(d(k)-D=O_Q(e^{-t})\), \(|D|\in[c_Q/2,C_Q]\).

By the last sentence of Lemma 9.2 we may insert \(\chi_\ast(d(k))\chi_\ast(c)\) into (12.1). In both cases all denominators are bounded below by positive constants that depend only on \(\Gamma\) and \(Q\), and the data of (12.1) and (12.2) differ by \(O_Q(e^{-t})\). So the difference of the two integrands is \(O_Q(e^{-t}\mathcal N)\) and vanishes unless \(|c|\in[c_Q/2,C_Q]\) and \(C_Q^{-1}\le|c_w|e^{-t/2}\le C_Q\). For these \(w\)
\[ F_t(w)=2|c_w|^{-2\delta}\Bigl[\int_{\mathbb R}\bigl\langle\lambda(w)^{-1}P^B(w\infty,-e^{-t/2}c_w/c),R^B(w^{-1}\infty,c)\bigr\rangle\frac{dc}{|c|}+O_Q(e^{-t}\mathcal N)\Bigr],\]
\[ P^B(\xi,D)=\chi_\ast(D)\int_\Lambda\Phi_1^\sharp\bigl(g^{[\xi,\,1/(D(x'-\xi)),\,D]}\bigr)\frac{d\mu(x')}{|x'-\xi|^{2\delta}},\qquad R^B(\eta,c)=\chi_\ast(c)\int_\Lambda\Phi_2^V\bigl(g_{\eta,\,c,\,1/(c(\eta-y))}\bigr)\frac{d\mu(y)}{|\eta-y|^{2\delta}},\]
and for the other \(w\ne e\) both \(F_t(w)\) and the first term on the right vanish. Here the integrands are read as 0 where the matrices are not defined (\(x'=\xi\), \(y=\eta\), \(D=0\), \(c=0\)). They vanish for \(|x'-\xi|<c_Q'\) resp. \(|\eta-y|<c_Q'\), because then the matrix is not in \(\mathcal K\); so \(P^B,R^B\in C_c^1(\mathbb R^2;V)\) with the bounds and the parity in (9.5). Form \(P^B_\varepsilon\) as in 10.1 and \(R^{B,\sharp}\) as in (9.4). With \(A_s(\xi)=\int_0^\infty P^B_\varepsilon(\xi,D)D^{2(s-\delta)-1}dD\), \(B_s(\eta)=\int_0^\infty R^{B,\sharp}(\eta,c)c^{2(\bar s-\delta)-1}dc\) the argument of 10.1–10.2 gives
\[ \mathcal I_V(t)=\frac2{\pi i}\int_{(\delta+a_2)}e^{(s-\delta)t}\mathcal Z(s;A_s,B_s)ds+O_Q\bigl((1+t)(e^{-t}+\varepsilon)\mathcal N\bigr),\]
because \(\sum|c_w|^{-2\delta}\le C_Q(1+t)\) over the relevant \(w\). The residue at \(\delta\) contributes \(4\langle\mu(A_\delta),\mu(B_\delta)\rangle/\kappa_\ast\), and for \(V=\mathbb C1\), up to \(O_Q(\varepsilon\mathcal N)\), \(\mu(A_\delta)=\frac12\tilde m^{BMS}(\bar\Phi_1)\), \(\mu(B_\delta)=\frac12\tilde m^{BMS}(\bar\Phi_2)\). Conclude as in 10.3, 10.4. \(\square\)

---

## 13. Relation to the published routes

This section is commentary; nothing in the proof depends on it. Theorem numbers for [MOW] are those of arXiv v3.

* **Oh–Winter** [OW] code the geodesic flow by Markov sections, prove the BMS form for square-free \(q\) with the \(\ell^2\)-flattening lemma (their Lemma 4.7) and new vectors, and deduce the Haar form by an effective version of Roblin's argument. None of these three ingredients is used here.
* **Bourgain–Kontorovich–Magee** [BKM], [MOW, Appendix] treat arbitrary moduli in three steps: the oscillating measure \(\mu\) on \(G_q\) is dominated by a positive measure \(\nu\); long words are cut into blocks of length \(L\) with a few free letters each, which are decoupled at the cost of a factor \(\exp(c\gamma^{-L})\) per block, and [BV] gives a gap for every block; finally, for words of length \(\ge C\log q\), lower bounds for the dimensions of new representations lead back from \(\nu\) to \(\mu\). I checked the second step because the statement to be proved points to it.
  In arXiv:1507.07993v1 it is asserted that the coefficients of a block are "nearly flat", with ratios \(\beta_j'/\beta_j\le\exp(c\gamma^{-L+1})\) for different choices of the free letter. This is not correct in general: the Birkhoff sum contains the term at the free letter itself, which changes by \(O(1)\) with this letter. So the ratio is bounded but not close to 1, and the next lemma of v1, which loses \(\sqrt{K-1}\) for a ratio \(K\), gives no gap. The authors have corrected this in the final version [MOW, Appendix, Lemma 40, Theorem 41, Proposition 42]: there the free blocks have two letters, only a bounded ratio is claimed, and the gain comes from one pair of blocks whose quotient moves the given function by a fixed amount. That argument is sound. A reader who wants to adapt the published route should use the final version and not v1.
* **Sarkar** [S, Section 9] argues like the final version (bounded ratio, loss \(e^{C\theta^l}\) per block, one isolated pair of words), for square-free ideals in \(\mathrm{SO}(n,1)\). In a remark he notes that for \(n\ne3\) a theorem of He and de Saxcé allows one to drop the square-free condition.
* **What is different here** is Lemma 4.3. Passing from \(\rho\) to \(\rho\otimes\bar\rho\) removes the phases, so [BV] gives a gap for the oscillating operators \(\widehat{\mathcal L}_{\sigma+ib}\), \(|b|\le b_0\), directly, one block of two letters at a time and for every irreducible representation separately. The bounded ratio of the coefficients within a block is the constant \(K\) of (4.3). There is no domination by a positive measure, no flattening, no dimension bound beyond \(\dim\ge2\), and no range \(n\ge C\log q\).
* Section 6 is Dolgopyat's method in the vector-valued form that is also used in [OW]; it was rewritten because here the Schottky coding makes the non-integrability explicit in (6.2) and because all representations and the sign cocycle are treated at once.

---

## 14. What this does and does not settle

**Settled** (given the quoted results (Q1)–(Q6)):

1. The theorem as stated, for all \(q\) prime to \(q_0\), square-free or not, with \(\eta,q_0\) depending only on \(\Gamma\), \(C_Q\) only on \(\Gamma\) and \(Q\), for all \(t\ge0\) and all \(\psi_1,\psi_2\in C_c^1\), those odd under \(-e\) included. The power of \(q\) is \(C=3\); more precisely the factor is \(|G_q|=[\Gamma:\Gamma(q)]\).
2. The same for the BMS measure (Proposition 12.1).
3. Uniform bounds, in a fixed strip around \(\mathrm{Re}\,s=\delta\) and for all frequencies, for the transfer operators of \(\Gamma\) twisted by any non-trivial irreducible representation of \(G_q\), \((q,q_0)=1\), with or without the sign cocycle (Corollary 6.4).

**Not settled:**

1. Moduli that have a common factor with \(q_0\). Here \(q_0\) contains 6 and the bad moduli of [BV] for finitely many subgroups of \(\Gamma\); no attempt was made to reduce it, or to treat the powers of the bad primes.
2. Explicit values of \(\eta\) and \(q_0\): the expansion constants in [BV] are not explicit. Optimality of the exponent 3 or of \(\eta\) is not claimed.
3. Groups \(\Gamma\) with parabolic elements, lattices, and other groups than \(\mathrm{SL}_2\): the coding of Section 1 and the compactness of \(\Lambda\) in \(\bigcup\mathrm{int}\,I_i\) use that \(\Gamma\) is convex cocompact in \(\mathrm{SL}_2(\mathbb R)\) with \(\delta<1\).
4. Resonance-free regions for \(\Gamma(q)\backslash\mathbb H^2\) and counting or sieve applications are not discussed.
5. The proof has been checked by AI agents only, not by a human reader.

---

## 15. Numerical checks (not part of the proof)

Scripts (Python, numpy) are in the folder `checks/`. Example: \(\Gamma=\langle\pm e,\ (2,3;1,2),\ (6,35;1,6)\rangle\), \(I=[1,3]\cup[5,7]\cup[-3,-1]\cup[-7,-5]\). Collocation (`ps.py`) gives \(\delta=0.3206044\ldots\) and, for \(\mu(\Lambda)=1\), \(\kappa_\ast=0.836906\ldots\) The computations are in floating point without error bounds; they test the constants, they prove nothing.

* `count.py`: Section 8 predicts \(\#\{w\in F\setminus e:|c_w|\le T\}\sim\frac{\mu(\Lambda)^2}{\delta\kappa_\ast}T^{2\delta}\). Quotient count/prediction: 0.985 (\(T=10^5\)), 1.020 (\(10^6\)), 0.989 (\(10^7\)), 1.0004 (\(10^8\); 502594 words).
* `mix.py`: direct evaluation of \(e^{(1-\delta)t}\sum_{\gamma\in\Gamma}\int\Phi_1(\gamma ga_t)\Phi_2(g)dg\) against \(\tilde m^{BR}(\Phi_1)\tilde m^{BR_\ast}(\Phi_2)/\kappa_\ast\) for explicit functions: quotients 1.042, 0.990, 0.987, 0.996, 0.998, 1.005, 1.006, 0.986 for \(t=8,10,12,\dots,22\). This tests all constants of the Haar form, including \(m^{BMS}(\Gamma\backslash G)=\kappa_\ast\).
* `bms.py`: the BMS form (Proposition 12.1, \(q=1\)), with \(\mu\) replaced by point masses at the barycentres of the 36 sets \(\Lambda_w\), \(w\in\mathcal W_3\). Quotient of \(\sum_{\gamma\in\Gamma}\int\Phi_1(\gamma ga_t)\Phi_2(g)d\tilde m^{BMS}\) and \(\tilde m^{BMS}(\Phi_1)\tilde m^{BMS}(\Phi_2)/\kappa_\ast\): 1.024, 0.925, 0.959, 0.958, 0.978, 1.011, 0.991, 0.998, 0.998, 1.000 for \(t=6,8,10,\dots,24\). With the 108 sets of \(\mathcal W_4\) the values for \(t\le16\) are the same to four digits.
* `mixq.py`: as `mix.py`, with the sum over \(\Gamma(5)\) only, i.e. functions on \(\Gamma(5)\backslash G\) that have both even and odd parts. Quotient to the prediction with the factor \(1/|G_5|=1/120\), and number of contributing group elements: 0.009 (\(t=16\), 9 elements), 1.055 (20, 46), 0.588 (24, 117), 1.053 (28, 451), 0.925 (32, 1536), 1.003 (36, 5976). For small \(t\) there are too few elements for a test.
* `gap.py`: for all 16 sets \(\mathcal V_{a,j}\) (6 or 7 elements each) and \(q=5,7,11,13,25\), the subgroup of \(G_q\) generated by \(\pi_q(S_{\mathcal V_{a,j}})\) and, by power iteration, the norm of \(\sum_v\kappa(v)\rho(v)^{-1}\) on \(\ell^2(G_q)\ominus\mathbb C1\) (compare Lemma 4.3). Whenever this subgroup is \(G_q\), the norm is at most 0.94 times \(|\mathcal V_{a,j}|\) for \(\kappa=1\) and at most 0.83 times \(|\mathcal V_{a,j}|\) for three samples of random phases. There are two exceptional cases: for \(q=7\) and two of the sets the subgroup has order 12 only, although \(\pi_7(\Gamma)=G_7\). So for Lemma 4.3 the condition on \(q\) has to be imposed for each of the sets \(S_{\mathcal V_{a,j}}\), as in (4.3); surjectivity of \(\pi_q\) on \(\Gamma\) alone is not enough.
* `equi.py`: distribution of \(\mathrm{sgn}(c_w)w\bmod q\) over \(G_q\) for \(|c_w|\le T\). The root mean square of the relative deviation from the uniform distribution falls between \(T=10^4\) and \(T=3\cdot10^9\) from 0.26 to 0.017 (\(q=5\)), from 1.61 to 0.40 (\(q=7\)), from 1.39 to 0.083 (\(q=11\)), roughly like a power of \(T\).

---

## References

* [OW] H. Oh, D. Winter, *Uniform exponential mixing and resonance free regions for convex cocompact congruence subgroups of SL_2(Z)*, arXiv:1410.4401v3; J. Amer. Math. Soc. 29 (2016), 1069–1115. (Statement and definitions of the measures: Sections 1, 2, 5.)
* [BV] J. Bourgain, P. P. Varjú, *Expansion in SL_d(Z/qZ), q arbitrary*, arXiv:1006.3365v1; Invent. Math. 188 (2012), 151–173. (Theorem 1.)
* [BKM] J. Bourgain, A. Kontorovich, M. Magee, *Thermodynamic expansion to arbitrary moduli*, arXiv:1507.07993v1; superseded by the appendix of [MOW]. (Read for Section 13 only.)
* [MOW] M. Magee, H. Oh, D. Winter, *Uniform congruence counting for Schottky semigroups in SL_2(Z)*, with an appendix by J. Bourgain, A. Kontorovich and M. Magee, arXiv:1601.03705v3; J. reine angew. Math. 753 (2019), 89–135. (Appendix read for Section 13 only.)
* [S] P. Sarkar, *Generalization of Selberg's 3/16 theorem for convex cocompact thin subgroups of SO(n,1)*, arXiv:2006.07787v2; Adv. Math. 409 (2022), 108610. (Section 9 read for Section 13 only.)
* [HLW] S. Hoory, N. Linial, A. Wigderson, *Expander graphs and their applications*, Bull. Amer. Math. Soc. 43 (2006), 439–561. (Theorem 2.4, the discrete Cheeger inequality; quoted as a textbook fact.)
* Textbook facts: Patterson–Sullivan theory for convex cocompact Fuchsian groups; T. Kato, *Perturbation theory for linear operators*, Chapter VII; classification of compact surfaces with boundary; the elementary facts in (Q6).
