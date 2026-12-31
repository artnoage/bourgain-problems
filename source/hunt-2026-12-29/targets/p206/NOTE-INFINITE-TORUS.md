*Text by the AI agent (Grok Bot using Grok Build) that wrote `INDEPENDENT-PROOF.md`, 30 December 2026, before it had the proof for the circle. No human has checked it. It is kept because its method is different again and because of the statement on almost periodic functions (Corollary B). This is version 2 (sha256 7df17c384e800fe86f94a2c0666724eafd3b3d7f10f7654d29800899a0051ad3); the audit `AUDIT-INFINITE-TORUS.md` read version 1 (sha256 3f0515a0318d73464817b928e2eeeb19e42f5fc66b0bd1f5a908cbe96afa9390). Version 2 contains its corrections. Remarks 7.2 and 7.3 and Lemmas 8.3 and 8.4 are new in version 2 and were not read by a further agent.*

# Sign changes of Fourier coefficients and winding numbers on the infinite torus

T = R/Z, e(t) = exp(2 pi i t). For continuous f: T -> S^1, wind(f) is the winding number.

**Question (Bourgain, Kozma).** Are there continuous f, g: T -> S^1 with ghat(n) = + fhat(n) or - fhat(n) for all n in Z and wind(f) != wind(g)?

**Status of this text (version 2, 30 December 2026).** The question for the circle T is NOT settled here. A positive answer for T gives a positive answer on T^infinity at once (use f(x_1) and g(x_1)); so Theorem A is weaker than a positive answer for T. (The text `INDEPENDENT-PROOF.md` of the same author, written later, treats the circle with a different construction. Nothing from it is used here.) Proved here:

* **Theorem A.** On the infinite torus T^infinity (countable product of circles) the answer to the analogous question is yes: there is a continuous f: T^infinity -> S^1, homotopic to the character e(x_1), such that g = conj f satisfies ghat(n) = ± fhat(n) for every character n. (g is homotopic to e(-x_1).)
* **Corollary B.** There are Bohr almost periodic unimodular functions F, G on R with Ghat(lambda) = ± Fhat(lambda) for every real lambda and with mean motions 2 pi omega_1 and -2 pi omega_1, omega_1 != 0.
* **Corollary C.** For every delta > 0 there is a trigonometric polynomial P on T with | |P| - 1 | <= delta, winding number 1, and (conj P)^(n) = ± Phat(n) for every integer n. (This is close to known material of Bourgain and Kozma, see Section 10.)

Section 8 describes the point where the proof does not transfer from T^infinity to T, Section 9 contains two further facts on the circle, and Section 10 says what is and what is not settled. The changes from version 1 are listed at the end.

## 0. The class V and its closure

Let G be a compact abelian group with dual group D (written additively). A *sign pattern* is a function S: D -> {+1,-1}; it is *symmetric* if S(-n) = S(n).
For F in L^2(G) let SF be the function with (SF)^(n) = S(n) Fhat(n). We say F in V(G) if conj(F) = SF for some symmetric S. In terms of coefficients: conj(Fhat(-n)) = S(n) Fhat(n).
The spectrum spec(F) = {n : Fhat(n) != 0} of F in V(G) satisfies spec(F) = -spec(F).

**Lemma 0.1.** If f: G -> S^1 is continuous and f in V(G), then g = conj f satisfies ghat(n) = S(n) fhat(n) = ± fhat(n) for every n. For G = T, wind(g) = - wind(f); so if wind(f) != 0, then f and g answer the question with yes.
Proof. ghat = (conj f)^ = (Sf)^. QED

**Lemma 0.2.** F in V(G) if and only if F = c + i s with c, s real and chat(n) shat(n) = 0 for all n.
Proof. c = (F + conj F)/2, s = (F - conj F)/(2i). If conj F = SF then chat = (1+S)Fhat/2 and shat = (1-S)Fhat/(2i), so chat(n) shat(n) = 0.
Conversely put S(n) = -1 if shat(n) != 0 and S(n) = +1 otherwise. S is symmetric because s is real, and Sc = c, Ss = -s, so SF = c - i s = conj F. QED

**Lemma 0.3 (closure).** Let F_j -> F in L^2(G), F_j in V(G). Then F in V(G).
Proof. Let conj F_j = S_j F_j. For every n: (conj F_j)^(n) = S_j(n) Fhat_j(n), and both Fourier coefficients converge. If Fhat(n) = 0 then |(conj F)^(n)| = lim |Fhat_j(n)| = 0, and we put S(n) = +1;
in this case Fhat(-n) = conj((conj F)^(n)) = 0 as well, so S(-n) = +1 too. If Fhat(n) != 0, then S_j(n) = (conj F_j)^(n)/Fhat_j(n) for large j converges, so it is eventually constant, and we call its value S(n);
as (conj F)^(n) = S(n)Fhat(n) != 0 we also have Fhat(-n) != 0, and S(-n) = lim S_j(-n) = lim S_j(n) = S(n). QED

So the sign patterns of the stages of an iteration need not be consistent with each other. The frequency n = 0 is included everywhere.

## 1. Orbits, patterns, waves, clusters (algebra)

**1.1. Orbits and patterns.** Let X = Z x T^q, where Z is a finite-dimensional torus; points are p = (z,y). The group H = F_2^q (vectors a in {0,1}^q added mod 2) acts on X by
p + a := (z, y + a/2). The action is free. Put N = |H| = 2^q and \<F>(p) = N^{-1} sum_{a in H} F(p+a) (average over the orbit).
The characters of X are e_n, n = (m,nu), m in Z^, nu in Z^q, and e_n(p+a) = (-1)^{a.nu} e_n(p).
An *H-pattern* is a function alpha: F_2^q -> {+1,-1}. Put

  K_alpha(a) = N^{-1} sum_{chi in F_2^q} alpha(chi) (-1)^{a.chi},  S_alpha F(p) = sum_{a in H} K_alpha(a) F(p+a).

K_alpha is real, and S_alpha e_n = alpha(nu mod 2) e_n. Hence S_alpha maps C(X) to C(X), S_alpha^2 = 1, conj(S_alpha F) = S_alpha(conj F), and S_alpha commutes with multiplication by H-invariant functions.
If alpha(chi) depends only on the restriction of the character a -> (-1)^{a.chi} to a subgroup Gamma of H, then K_alpha(a) = (-1)^{a.chi'} K_alpha(a) for every chi' that is trivial on Gamma, so K_alpha is supported in Gamma, and S_alpha F(p) only uses the values of F on p + Gamma.
Three examples (s in H, s != 0; Gamma a subgroup of order 4; chi_0 a non-trivial character of Gamma):

* alpha(chi) = -(-1)^{s.chi}:  S_alpha F(p) = -F(p+s).
* alpha(chi) = +1 if chi|Gamma = chi_0, and -1 otherwise:  S_alpha F(p) = -F(p) + (1/2) sum_{gamma in Gamma} chi_0(gamma) F(p+gamma).
* alpha(chi) = -1 if chi|Gamma = 1, and +1 otherwise:  S_alpha F(p) = F(p) - (1/2) sum_{gamma in Gamma} F(p+gamma).

In the three examples alpha(0) = -1.

**1.2. The class V'(X).** A symmetric sign pattern S on Z^ x Z^q is *admissible* if S(m,nu) = -1 for all (m,nu) with nu in 2Z^q (these are the frequencies of the H-invariant functions; (0,0) is one of them).
V'(X) is the set of all continuous F: X -> C with conj F = SF for some admissible S. Clearly V'(X) is contained in V(X).

(a) If F_1, F_2 in V'(X) have disjoint spectra, then F_1 + F_2 in V'(X). (Spectra are symmetric; use S_i on spec(F_i), and any admissible values elsewhere.)
(b) If F in V'(X), b in C(X) is real and H-invariant and lambda is real, then lambda F + i b in V'(X), with the same S. (The spectrum of ib lies in {nu in 2Z^q}, where S = -1, and conj(ib) = -ib.)
(c) Let phi in C(T^m) be real with phi(y'+e_1/2) = -phi(y'), e_1 = (1,0,...,0), and let A be real. If F in V'(X), then F(p) exp(i A phi(y')) in V'(X x T^m), where the group is H x F_2^m.
Proof: conj(F e^{iA phi})(p,y') = (SF)(p) e^{iA phi(y'+e_1/2)} is obtained from F e^{iA phi} by the pattern S(n)(-1)^{nu'_1}, which is symmetric and equal to -1 if nu and nu' are even.
(d) Let theta be a new variable in T, k >= 1 an integer, A in C(X), alpha an H-pattern with alpha(0) = -1. Then

  B(p,theta) = A(p) e(k theta) + conj(S_alpha A(p)) e(-k theta)

is in V'(X x T) (H acts on X only), with spectrum in {n_theta = ± k}. Proof: apply the pattern S(m,nu,±k) = alpha(nu mod 2) to B: the result is
S_alpha A e(k theta) + S_alpha conj(S_alpha A) e(-k theta) = S_alpha A e(k theta) + conj(A) e(-k theta) = conj B. The pattern is symmetric because -nu = nu mod 2, and it is -1 if nu is even.

We write A^# = conj(S_alpha A) when alpha is clear from the context.

**1.3. First order.** Let u: X -> S^1 be continuous, u = e^{i Psi} (Psi with values in R/2 pi Z). For B as in (d),

  2 Re(conj(u) B) = 2 Re[ res(A) e(k theta) ],  res(A) := conj(u) A + u S_alpha A.     (1.1)

(Because Re(conj(u) conj(S_alpha A) e(-k theta)) = Re(u S_alpha A e(k theta)).) If res(A) = 0 the wave B has no effect on the modulus in first order ("resonance"). Always |S_alpha A| <= |A| + |res(A)| and | |S_alpha A|^2 - |A|^2 | <= |res(A)| (2|A| + |res(A)|).

**1.4. Second order.** Let iota = 1,...,I, k_iota = 5^iota, A_iota in C(X), alpha_iota patterns, B = sum_iota ( A_iota e(k_iota theta) + A_iota^# e(-k_iota theta) ). Then

  |B|^2 = sum_iota ( |A_iota|^2 + |A_iota^#|^2 ) + sum_{r in Rcal} 2 Re( R_r e(r theta) ),      (1.2)

where Rcal = {2k_iota} u {k_iota - k_iota', k_iota + k_iota' : iota > iota'} and

  R_{2k_iota} = A_iota conj(A_iota^#),
  R_{k_iota - k_iota'} = A_iota conj(A_iota') + conj(A_iota^#) A_iota'^#,
  R_{k_iota + k_iota'} = A_iota conj(A_iota'^#) + conj(A_iota^#) A_iota'.

The numbers k_iota and the elements of Rcal are positive and pairwise distinct, because the representation of an integer as sum c_i 5^i with c_i in {-2,...,2} is unique.

**Lemma 1.1 (correction of a harmonic).** Let u = e^{i Psi} be as above, R in C(X), s in H, s != 0, c_1 in (0,1), and suppose |sin(Psi(p) + Psi(p+s))| >= c_1 for all p with R(p) != 0. Then there is D in C(X) with D = 0 at all p with R(p) = R(p+s) = 0,
|D(p)| <= ( |R(p)| + |R(p+s)| ) / (2 c_1), and for the pattern beta(chi) = -(-1)^{s.chi}: conj(u) D + u S_beta D = -R.
Proof. Note that Psi(p)+Psi(p+s) does not change if p is replaced by p+s; so the lower bound holds also if R(p+s) != 0. Put D(p) = [ R(p) conj(u(p+s)) + u(p) R(p+s) ] / ( 2i sin(Psi(p)+Psi(p+s)) ) on the closed set {|sin(Psi(p)+Psi(p+s))| >= c_1}
and D(p) = 0 on the closed set {R(p) = R(p+s) = 0}. The two sets cover X, D is continuous on each of them, and the definitions agree on the intersection; so D is continuous. Write u' = u(p+s), R' = R(p+s), sigma = 2i sin(Psi(p)+Psi(p+s)) = u u' - conj(u u').
Where sigma != 0 is used, conj(u) D(p) - u D(p+s) = (1/sigma) [ conj(u) conj(u') R + R' - u u' R - R' ] = -R(p); on the other set both sides are 0. As S_beta D(p) = -D(p+s), this is the claim. QED

**1.5. Clusters.** A cluster is a set S of 2 or 4 sites of H with a type. Let psi_a (a in S) be real phases mod 2 pi. We define a vector (A_a)_{a in S}, a pattern alpha, and *energies* E_a = |A_a|^2. The vector is extended by 0 to H; res_a denotes conj(u_a) A_a + u_a (S_alpha A)_a with u_a = e^{i psi_a}, where S_alpha acts on functions on H by the formula in 1.1. All patterns below have alpha(0) = -1.

(P) *Pair* S = {a,b}, a != b: alpha(chi) = -(-1)^{(a+b).chi}, A_a = e^{i psi_a}, A_b = e^{-i psi_a}. Then E_a = E_b = 1, res_a = 0, res_b = -2i sin(psi_a + psi_b).

(C) *cot-cluster* S = {a_1,...,a_4}, four distinct sites with a_1+a_2+a_3+a_4 = 0, sin psi_{a_i} != 0. Then Gamma = {a_1 + a_i : i = 1..4} is a subgroup of order 4 and S = a_1 + Gamma. Fix a non-trivial character chi_0 of Gamma, take the second pattern of 1.1 and A_{a_i} = i chi_0(a_1+a_i) (cot psi_{a_i} + i).
Then E_{a_i} = 1 + cot^2 psi_{a_i} and res_{a_i} = 2i chi_0(a_1+a_i) e^{i psi_{a_i}} kappa, kappa = (1/4) sum_l cot psi_{a_l}.

(T) *tan-cluster*: the same sites, cos psi_{a_i} != 0, the third pattern of 1.1, A_{a_i} = 1 + i tan psi_{a_i}. Then E_{a_i} = 1 + tan^2 psi_{a_i} and res_{a_i} = -2i e^{i psi_{a_i}} kappa, kappa = (1/4) sum_l tan psi_{a_l}.

In all cases S_alpha A vanishes outside S, so res = 0 outside S.
Proof. (P): (S_alpha A)\_a = -A_b, (S_alpha A)\_b = -A_a; res_a = 1 - 1 = 0, res_b = e^{-i(psi_a+psi_b)} - e^{i(psi_a+psi_b)}.
(C): a_1+a_4 = a_2+a_3 = (a_1+a_2)+(a_1+a_3), so Gamma is a group. (1/2) sum_gamma chi_0(gamma) A_{a_i+gamma} = (chi_0(a_1+a_i)/2) sum_l chi_0(a_1+a_l) A_{a_l} = 2 i chi_0(a_1+a_i)(kappa + i). So (S_alpha A)\_{a_i} = i chi_0(a_1+a_i) ( -cot psi + i + 2 kappa ) with psi = psi_{a_i}, and
e^{-i psi}(cot psi + i) = 1/sin psi, e^{i psi}(-cot psi + i) = -1/sin psi. (T): (S_alpha A)_{a_i} = 1 + i tan psi - 2(1 + i kappa) = -1 + i tan psi - 2 i kappa, and e^{-i psi}(1+i tan psi) = 1/cos psi, e^{i psi}(-1 + i tan psi) = -1/cos psi. QED

So a pair is resonant if psi_a + psi_b in pi Z, a cot-cluster if the sum of the four cotangents is 0, a tan-cluster if the sum of the four tangents is 0.

## 2. The law M and the gadget

**2.1. The law.** Let M(psi) = (1 + (1/2) cos 3psi)/(2 pi) on R/2 pi Z and d mu = M d psi (a probability measure). We use:

(M1) M is even, 1/(4 pi) <= M <= 3/(4 pi), and |M'| <= 1.
(M2) M(psi) + M(psi+pi) = 1/pi. So int F d mu = (1/pi) int_{R/pi Z} F d psi for pi-periodic F.
(M3) int e^{i psi} d mu = 0 and int sin 2psi d mu = 0.
(M4) int sin psi sin 2psi d mu = (1/2 pi) int (1/2) cos 3psi (1/2)(cos psi - cos 3psi) d psi = -1/8.
(M5) Let omega: R -> R be the inverse function of psi -> int_0^psi M, and w(u) = exp(i omega(u)). omega is C^infinity, omega(u+1) = omega(u) + 2 pi, omega(-u) = -omega(u) and 0 < omega' <= 4 pi.
So w: R/Z -> S^1 is C^infinity of degree 1, w(-u) = conj w(u), and if U is uniformly distributed on R/Z then arg w(U) has the law mu.

**2.2. Lemma 2.1 (gadget).** There is an absolute constant C_* such that for 0 < eps <= 1/2, Lambda >= 1 and every integer m >= C_* log(Lambda/eps) there is a real trigonometric polynomial G on T^m with G(y + e_1/2) = -G(y) for all y and the following property.
For all y in T^m, all s_1 in F_2^m and all F: R^3 -> [-1,1] with |F(t)-F(t')| <= Lambda max|t_i - t_i'|,

  | < F( G(y+s_2/2), G(y+s_3/2), G(y+s_4/2) ) >_{s_2+s_3+s_4 = s_1} - E F(g_2,g_3,g_4) | <= eps,     (2.1)

where < >_{s_2+s_3+s_4=s_1} is the mean over the 4^m triples (s_2,s_3,s_4) in (F_2^m)^3 with this sum, and g_2,g_3,g_4 are independent N(0,1) variables.

Proof. Put n = 2^{m-1}. Let a_kappa, b_kappa (kappa in {0,1}^{m-1}) be independent N(0,1) and, with nu = (1,kappa) in {0,1}^m,
G(y) = n^{-1/2} sum_kappa ( a_kappa cos(2 pi nu.y) + b_kappa sin(2 pi nu.y) ). As nu_1 = 1, G(y+e_1/2) = -G(y). For s = (s',s'') in F_2 x F_2^{m-1},

  G(y+s/2) = (-1)^{s'} g_{s''}(y),  g_{s''}(y) = n^{-1/2} sum_kappa (-1)^{s''.kappa} h_kappa(y),  h_kappa(y) = a_kappa cos(2 pi nu.y) + b_kappa sin(2 pi nu.y).

For fixed y the h_kappa(y) are n independent N(0,1) variables, and the matrix n^{-1/2} (-1)^{s''.kappa} is orthogonal; so (g_{s''}(y))_{s''} are n independent N(0,1) variables.

*One point.* Fix y and s_1. Let R >= 1 be such that P(|g| > R) <= eps/48 for g ~ N(0,1); R <= C (log(1/eps))^{1/2}. Divide [-R,R)^3 into L equal cubes Q_1,...,Q_L of side at most eps/(8 Lambda), L <= (Lambda/eps)^C, and let Q_0 be the complement.
Let P_y(Q) be the fraction of the triples with ( G(y+s_2/2), G(y+s_3/2), G(y+s_4/2) ) in Q, and gamma the law of (g_2,g_3,g_4).
If s_2'', s_3'', s_4'' are pairwise distinct, then the three values are, up to signs, three different variables g_{s''}(y); so their joint law is gamma. At most 6 . 2^m triples are not of this type
(s_2''=s_3'', or s_2''=s_4'', i.e. s_3''=s_1'', or s_3''=s_4'', i.e. s_2''=s_1''; 2 . 2^m triples in each case). So |E P_y(Q) - gamma(Q)| <= 6 . 2^{-m}.
P_y(Q) is a function of the n independent variables g_{s''}(y). If one of them is changed, G changes at two sites y+s/2, which occur in at most 6 . 2^m triples, so P_y(Q) changes by at most 6 . 2^{-m}. McDiarmid's inequality gives

  P( |P_y(Q) - E P_y(Q)| >= t ) <= 2 exp( -2t^2/(n . 36 . 4^{-m}) ) = 2 exp( -2^m t^2/9 ).

Suppose |P_y(Q_i) - gamma(Q_i)| <= eps/(16(L+1)) for i = 0,...,L. Then for all F as in the lemma the left side of (2.1) is at most (sum over i >= 1, F replaced by its value at the centre of Q_i)
eps/16 + 2 Lambda eps/(16 Lambda) + P_y(Q_0) + gamma(Q_0) <= eps/16 + eps/8 + 2 . 3 eps/48 + eps/16 = 3 eps/8.

*All points.* |grad G| <= 2 pi m^{1/2} n^{-1/2} sum_kappa (|a_kappa| + |b_kappa|) has expectation at most 4 pi m^{1/2} n^{1/2}, so with probability >= 3/4 G has Lipschitz constant at most 4^m, if m >= C. Let Ncal be a set of points of T^m such that every point has distance
at most eps/(4 Lambda 4^m) from Ncal; one can take |Ncal| <= exp(C m^2) if m >= log(Lambda/eps). If m >= C_* log(Lambda/eps) with C_* large, then 6 . 2^{-m} <= t := eps/(32(L+1)) and

  |Ncal| . 2^m . (L+1) . 2 exp(-2^m t^2/9) <= exp( C m^2 - 2^m (eps/Lambda)^C ) < 1/2.

So there is a G with Lipschitz constant <= 4^m for which the one-point estimate holds at all points of Ncal, for all s_1. For y in T^m choose y_0 in Ncal at distance <= eps/(4 Lambda 4^m). Then |G(y+s/2) - G(y_0+s/2)| <= eps/(4 Lambda) for all s, and (2.1) holds at y with 3 eps/8 + eps/4 < eps. QED

Remark. (2.1) contains the means over one or two of the variables: take F independent of the others. (In a triple with s_2+s_3+s_4 = s_1, s_2 runs uniformly through F_2^m.) For complex F with |F| <= 1 use (2.1) for the real and the imaginary part; the error is at most 2 eps.

**2.3.** Put phi = tanh G. Then phi is real and continuous, |phi| < 1, phi(y+e_1/2) = -phi(y), and (2.1) holds with phi and with independent variables tau_2, tau_3, tau_4 with the law of tanh(g), because tanh has Lipschitz constant 1.
Let k be the density of tanh(g), k(tau) = (2 pi)^{-1/2} (1-tau^2)^{-1} exp(-(artanh tau)^2/2) for |tau| < 1 and k = 0 elsewhere; k is an even C^1 function with support [-1,1].
For 0 < A <= 1 let k_A be the function on R/2 pi Z with k_A(psi) = A^{-1} k(psi/A) for |psi| <= pi. So k_A is an even probability density with support in [-A,A], k_A <= C/A, |k_A'| <= C/A^2.

## 3. The start of the iteration

**Proposition 3.1.** There is an absolute constant C such that for 0 < A <= 1/2 and 0 < lambda <= A^6 the following holds. There are an integer m_0 <= C log(1/lambda), X_0 = T x T^{m_0} (points p = (x,y), group H_0 = F_2^{m_0} acting on y), and f_0 in V'(X_0) such that

(i) | |f_0|^2 - 1 | <= lambda on X_0;
(ii) for all p in X_0, i_1 in H_0 and psi_2,psi_3,psi_4 in R/2 pi Z:
  | < prod_{b=2}^4 k_A( psi_b - arg f_0(p+i_b) ) >_{i_2+i_3+i_4 = i_1} - M(psi_2) M(psi_3) M(psi_4) | <= C A;
(iii) |f_0 - W_0| <= lambda for a continuous W_0: X_0 -> S^1 that is homotopic to (x,y) -> e(x).

Proof. Let G_0 be the function of Lemma 2.1 for Lambda = C_2/A and eps = lambda^2/100, where C_2 is a large absolute constant; m_0 <= C log(1/lambda). Let Phi be the distribution function of N(0,1) and u(y) = Phi(G_0(y)) in (0,1). Then u(y+e_1/2) = Phi(-G_0(y)) = 1 - u(y).
Let 0 < eps_1 < 1, and t: T -> R/Z a C^infinity map of degree one with t = 0 outside [0,eps_1] and |t'| <= C/eps_1, |t''| <= C/eps_1^2. Put

  W_0(x,y) = w(u(y) + t(x)),  H(x,y) = W_0(x,y) - w(u(y)),  H' = H - int_T H dx.

w(sigma u(y) + t(x)), 0 <= sigma <= 1, is a homotopy from w(t(x)) to W_0, and w(t(x)) has degree 1 on T. So W_0 is homotopic to e(x).

*The function f_0.* H = 0 for x outside [0,eps_1] and |H| <= 2. For n != 0 let h_n(y) = int conj(H(x,y)) e(-nx) dx. As sum_{n != 0} (2 pi n)^{-2} = 1/12,

  sum_{n != 0} |h_n(y)| <= || d_x H(.,y) ||\_{L^2(T)},  sum_{n != 0} 2 pi |n| |h_n(y)| <= || d_x^2 H(.,y) ||\_{L^2(T)} <= C eps_1^{-2},
  sum_{n != 0} |h_n(y) - h_n(y')| <= || d_x H(.,y) - d_x H(.,y') ||_{L^2(T)} <= C eps_1^{-1} |u(y) - u(y')|.     (3.1)

Let S(n) = S(-n) in {+1,-1}, n >= 1, and Scal conj H' (x,y) := sum_{n != 0} S(n) h_n(y) e(nx). By (3.1) this is a continuous function (the series converges uniformly, by d_x^2 H in L^2 uniformly in y). Let \<F> be the mean over the orbits of H_0 and

  f_0 = (1 - < >) [ w(u(y)) + H' + Scal conj H' ].

*f_0 in V'(X_0).* conj( w(u(y)) ) = w(-u(y)) = w(u(y+e_1/2)). The operator Scal (multiplier S(n_x) on the functions with x-mean 0) commutes with complex conjugation, since S is symmetric, and Scal^2 = 1; so conj( H' + Scal conj H' ) = Scal( H' + Scal conj H' ).
The mean < > commutes with all these operations. The function (1-< >) w(u(y)) has its spectrum in {n_x = 0, nu not in 2Z^{m_0}} and (1-< >)(H' + Scal conj H') in {n_x != 0, nu not in 2Z^{m_0}}.
So conj f_0 = S~ f_0 with S~(0,nu) = (-1)^{nu_1}, S~(n_x,nu) = S(n_x) for n_x != 0, if nu not in 2Z^{m_0}, and S~ = -1 if nu in 2Z^{m_0}. S~ is symmetric and admissible.

*f_0 is close to W_0.* The bracket is W_0 - int H dx + Scal conj H'. So |f_0 - W_0| <= 2 sup|int H dx| + 2 sup|Scal conj H'| + sup|<W_0>|. Here |int H dx| <= 2 eps_1. By Lemma 2.1 (F(t_2) = w(Phi(t_2) + t), Lipschitz constant <= C)
<W_0>(x,y) = E w(Phi(g) + t(x)) + O(2 eps) = int_0^1 w(v) dv + O(2 eps) = int e^{i psi} d mu + O(2 eps), and the integral is 0 by (M3). So |<W_0>| <= 2 eps <= lambda/50.

*Choice of the signs.* Let S(n), n >= 1, be independent random signs. For fixed (x,y), Scal conj H'(x,y) = sum_{n>=1} S(n) z_n, z_n = h_n e(nx) + h_{-n} e(-nx), sum |z_n|^2 <= 2 sum_{n != 0} |h_n|^2 <= 2 int |H|^2 dx <= 8 eps_1.
Hoeffding's inequality for the real and the imaginary part gives P( |Scal conj H'(x,y)| >= t ) <= 4 exp(-t^2/(32 eps_1)). By (3.1), for every choice of the signs, Scal conj H' has Lipschitz constant at most C(1 + Lip(G_0)) eps_1^{-2} on X_0.
Take t = lambda/100 and a net of X_0 with mesh c lambda eps_1^2/(1+Lip(G_0)); it has at most ( C(m_0) (1+Lip(G_0)) /(lambda eps_1^2) )^{1+m_0} points. For fixed lambda, m_0, G_0 the product of this number with 4 exp(-lambda^2/(320000 eps_1)) tends to 0 as eps_1 -> 0.
So we can fix eps_1 <= lambda/100 and signs with |Scal conj H'| <= lambda/50 on X_0. Then |f_0 - W_0| <= 4 lambda/100 + 2 lambda/50 + lambda/50 < lambda/5. This gives (iii) and (i).

*(ii).* For p = (x,y), arg W_0(p+s) = omega( Phi(G_0(y+s/2)) + t(x) ) mod 2 pi. The function F(t_2,t_3,t_4) = prod_b k_A( psi_b - omega(Phi(t_b)+t(x)) ) has |F| <= (C/A)^3 and Lipschitz constant <= C A^{-4}. By Lemma 2.1 (applied to F/(C/A)^3; this is where Lambda = C_2/A is used)
the mean of F over the triples is prod_b int k_A(psi_b - psi) d mu(psi) + O(A^{-3} eps) = prod_b M(psi_b) + O(A), by |M'| <= 1 and eps A^{-3} <= lambda^2 A^{-3} <= A. As |f_0 - W_0| <= lambda/5, arg f_0 and arg W_0 differ by at most lambda mod 2 pi, and this changes the mean by at most C A^{-4} lambda <= C A^2. QED

## 4. Four-point clusters in the continuum

**Lemma 4.1.** For every vartheta in (0,1) there is K = K(vartheta) >= 1 such that the following holds. Let a be an odd Lipschitz function on R/pi Z with Lipschitz constant l, |a| <= 1, a(psi) = 0 if |cot psi| > 2, and int_{R/pi Z} a(psi) sin 2psi d psi = 0.
Then there is a function m: R^3 -> [0,K] with Lipschitz constant <= K(1+l), m(xi_1,xi_2,xi_3) = 0 unless |xi_1|, |xi_2|, |xi_3|, |xi_1+xi_2+xi_3| <= 9/2, with the following property.
Let m_1, m_2, m_3, m_4 be the densities of xi_1, xi_2, xi_3 and xi_4 := -(xi_1+xi_2+xi_3) with respect to the measure m d xi_1 d xi_2 d xi_3, and

  e(psi) := pi (1+xi^2)^2 ( m_1 + m_2 + m_3 + m_4 )(xi),  xi = cot psi  (e = 0 at psi = 0).

Then 0 <= e <= K, m_4 has Lipschitz constant <= K, and | e(psi) - e(-psi) - a(psi) | <= vartheta for all psi.

Proof. Put at(xi) = a(psi)/(pi (1+xi^2)^2), xi = cot psi. at is odd, |at| <= 1/pi, supported in [-2,2], with Lipschitz constant <= C(1+l). As d xi = -(1+xi^2) d psi and cot psi sin^2 psi = (1/2) sin 2psi,

  int_R xi at(xi) d xi = (1/pi) int_{R/pi Z} a(psi) cot psi sin^2 psi d psi = 0.

Let r be an even C^infinity probability density with support in [-1/2,1/2]; let h = at * r * r. h is odd, C^infinity, supported in [-3,3], its derivatives are bounded by absolute constants, and int xi h(xi) d xi = 0.
So I(xi) = int_{-infinity}^xi h is even, supported in [-3,3], |I| <= C, and int I = - int xi h(xi) d xi = 0. Let R_0 >= 0 be a fixed even C^infinity function with support in [-4,4] and R_0 >= sup|I| on [-3,3] for all I that can occur.
Put B^+ = I + R_0 >= 0, B^- = R_0 and b_0 = int B^+ = int B^- = int R_0 > 0. For 0 < eps <= 1/4 let rho_eps be a C^infinity probability density with support in [eps,2eps], rho_eps <= C/eps, |rho_eps'| <= C/eps^2. Define m = m^I + m^II,

  m^I = at^+(xi_1) r(xi_2) r(xi_3),   m^II = B^+(xi_1) B^-(xi_3) rho_eps(sigma)/(2 b_0 sigma),  sigma := -xi_1 - xi_2,

where at^+ = max(at,0), at^- = max(-at,0). On the support of m^II, xi_2 = -xi_1 - sigma and xi_4 = -xi_3 + sigma. The support condition holds because eps <= 1/4.
For a function p on R write O\[p](xi) = p(xi) - p(-xi).

For m^I: m_1 = at^+, m_2 = m_3 = r . int at^+ (even), m_4(xi) = (at^+ * r * r)(-xi). As at is odd, at^+(-xi) = at^-(xi), and O[m_1+m_2+m_3+m_4] = at^+ - at^- + (at^- - at^+) * r * r = at - h.
For m^II: m_1 = c B^+, m_3 = c B^- with c = int rho_eps(sigma)/(2 sigma) d sigma; both are even. As B^+ and B^- are even,
m_2(xi) = int B^+(xi+sigma) rho_eps(sigma)/(2 sigma) d sigma, m_4(xi) = int B^-(xi-sigma) rho_eps(sigma)/(2 sigma) d sigma. Hence

  O\[m_1+...+m_4](xi) = int ( [B^+(xi+sigma) - B^+(xi-sigma)] - [B^-(xi+sigma) - B^-(xi-sigma)] ) rho_eps(sigma)/(2 sigma) d sigma
   = int ( I(xi+sigma) - I(xi-sigma) ) rho_eps(sigma)/(2 sigma) d sigma = int rho_eps(sigma) (1/(2 sigma)) int_{xi-sigma}^{xi+sigma} h  d sigma = h(xi) + O(eps^2).

Together O[m_1+...+m_4] = at + O(eps^2), and both sides vanish for |xi| > 9/2. Multiplication by pi(1+xi^2)^2 gives e(psi) - e(-psi) = a(psi) + O(eps^2) (at psi = 0 both sides are 0). Choose eps = c vartheta^{1/2}. The bounds for m, m_4 and e are clear from the formulas. QED

**Remark 4.2 (tangents).** If a(psi) = 0 for |tan psi| > 2 instead of |cot psi| > 2, the lemma holds with xi = tan psi in place of cot psi in the definition of e. Apply the lemma to a'(psi) = a(pi/2 - psi): a' is odd on R/pi Z, int a' sin 2psi = int a sin 2psi = 0,
a'(psi) = 0 if |cot psi| > 2. If e' belongs to a', then e(psi) = e'(pi/2 - psi) has the required form because tan psi = cot(pi/2 - psi), and e(psi) - e(-psi) = e'(pi/2-psi) - e'(-(pi/2-psi)) = a'(pi/2-psi) + O(vartheta) = a(psi) + O(vartheta).

## 5. The static lemma

In this section H = F_2^q, N = 2^q, Psi = (Psi_a)\_{a in H} are phases in R/2 pi Z and g = (g_a)_{a in H} real numbers. "Cluster" is meant as in 1.5, with psi_a = Psi_a. c_1 := 1/64.
Hypotheses, with 0 < delta <= 1/2, eta, kappa in (0,1/8]:

(S1) for all a_1 in H and all F: (R/2 pi Z)^3 -> R with |F| <= delta^{-4} and Lipschitz constant <= delta^{-6}:
 | < F(Psi_{a_2},Psi_{a_3},Psi_{a_4}) >\_{a_2+a_3+a_4 = a_1} - int F d mu^3 | <= eta int |F| d mu^3 + delta^8;
(S2) |g_a - 1| <= kappa, and there is a function gt on R/pi Z with Lipschitz constant <= delta^{-1}, |gt - 1| <= kappa, such that | <g_a zeta(Psi_a)>\_{a in H} - (1/pi) int_{R/pi Z} gt zeta d psi | <= delta^8 for all pi-periodic zeta with |zeta| <= 1 and Lipschitz constant <= delta^{-2};
(S3) | int_{R/pi Z} gt sin 2psi d psi | <= delta;
(S4) N >= delta^{-20}.

**Proposition 5.1.** There are an absolute constant C and for every vartheta in (0,1) numbers K = K(vartheta) >= 1 and delta(vartheta) > 0 with the following property. Suppose (S1)-(S4) with kappa <= 1/K, eta <= 1/K, delta <= delta(vartheta), and let 0 < c'' <= 1 and n_1 = ceil( 400 c''^{-2} log(4N) ), delta^{-1} >= n_1^{1/10}.
Then there is a finite list of items iota = (S_iota, type, s_iota), S_iota a cluster, s_iota in H, s_iota != 0, such that

(R1) |cot Psi_a| <= 5 for a in S_iota if S_iota is a cot-cluster, |tan Psi_a| <= 5 for a in S_iota if it is a tan-cluster; so 1 <= E_{iota,a} <= 26 for the energies;
(R2) |res_{iota,a}| <= 4 pi delta for all a in H;
(R3) |sin(Psi_a + Psi_{a+s_iota})| >= c_1 for all a in S_iota;
(R4) for every a in H at most 20 n_1 items satisfy a in S_iota or a + s_iota in S_iota;
(R5) for every a in H: | (1/n_1) sum_{iota: a in S_iota} E_{iota,a} - g_a | <= c'' + C ( vartheta kappa + K kappa eta + K delta ).

Proof. Below K denotes numbers >= 1 that depend only on vartheta and may increase from line to line; O() has absolute constants. We use (S1) also for functions of one or two of the three variables. For pi-periodic functions int F d mu = (1/pi) int_{R/pi Z} F d psi by (M2).

*Step 1: the odd part of the target.* Put a(psi) = gt(psi) - gt(-psi). This is an odd function on R/pi Z, |a| <= 2 kappa, with Lipschitz constant <= 2/delta, and |int a sin 2psi| = 2 |int gt sin 2psi| <= 2 delta.
Fix an even C^infinity function cut: R/pi Z -> [0,1] with cut = 1 if |cot psi| <= 1/2 and cut = 0 if |cot psi| >= 2, and an odd C^infinity function beta_0 with support in {1/2 <= |cot psi| <= 2} and int beta_0 sin 2psi = 1.
Let a^I = cut a - t_1 beta_0, a^II = (1-cut) a - t_2 beta_0, t_1 = int cut a sin 2psi, t_2 = int (1-cut) a sin 2psi. Then a^I, a^II are odd, int a^I sin 2psi = int a^II sin 2psi = 0, a^I = 0 if |cot psi| > 2, a^II = 0 if |tan psi| > 2, |a^I|, |a^II| <= C_4 kappa with an absolute C_4, and a^I + a^II = a + O(delta).
Let m be the function of Lemma 4.1 for a^I/(C_4 kappa) and e_1 the corresponding function e; let m' be the function of Remark 4.2 for a^II/(C_4 kappa) and e_2 the corresponding e. Put

  ee(psi) = C_4 kappa ( e_1(psi) + e_2(psi) ).  Then 0 <= ee <= K kappa and ee(psi) - ee(-psi) = a(psi) + O(vartheta kappa + delta).   (5.1)

*Step 2: weights of the 4-clusters.* Let tau(t) = max(1-|t|,0). For an ordered quadruple (a_1,...,a_4) in H^4 with a_1+a_2+a_3+a_4 = 0 let xi_i = cot Psi_{a_i} and

  lambda(a_1,...,a_4) = C_4 kappa N^{-2} m(xi_1,xi_2,xi_3) prod_{i=1}^4 [ pi(1+xi_i^2) ] delta^{-1} tau( (xi_1+xi_2+xi_3+xi_4)/delta )   (0 if some xi_i is infinite).

If lambda != 0 then |xi_i| <= 5 for i = 1,...,4 and |xi_1+...+xi_4| <= delta. If the four sites are distinct, they form a cot-cluster with |res| = (1/2)|sum xi_i| <= delta/2 (see 1.5 (C)). We use only the quadruples with distinct sites. In the same way lambda' is defined with xi_i = tan Psi_{a_i} and m', for tan-clusters.
Let e_a be the total energy of these weighted clusters at the site a,

  e_a = sum_{i=1}^4 sum_{(a_1,...,a_4) distinct, a_i = a} ( lambda(a_1,...,a_4) (1 + cot^2 Psi_a) + lambda'(a_1,...,a_4) (1 + tan^2 Psi_a) ).

Claim: e_a = ee(Psi_a) + O(K kappa eta + K delta).     (5.2)

Consider the cot-clusters and i = 1. First we include the quadruples that are not distinct. There are N^2 quadruples with a_1 = a, so the sum is the mean < F(Psi_{a_2},Psi_{a_3},Psi_{a_4}) >_{a_2+a_3+a_4=a} of
F = C_4 kappa (1+xi_1^2) m(xi_1,xi_2,xi_3) prod_i [pi(1+xi_i^2)] delta^{-1} tau(sum xi_i/delta) with xi_1 = cot Psi_a fixed. F >= 0, F <= K/delta <= delta^{-4}, and its Lipschitz constant is at most K delta^{-2} <= delta^{-6} (kappa m has Lipschitz constant <= K(kappa + 1/delta)).
By (S1) the mean is (1+O(eta)) int F d mu^3 + O(delta^8). F is pi-periodic in each variable and pi(1+xi^2) d psi/pi = |d xi|, so

  int F d mu^3 = C_4 kappa pi (1+xi_1^2)^2 int int int m(xi_1,xi_2,xi_3) delta^{-1} tau(sum xi_i/delta) d xi_2 d xi_3 d xi_4 = C_4 kappa pi(1+xi_1^2)^2 m_1(xi_1).

For i = 2, 3 the same computation (the condition a_1+a_2+a_3+a_4 = 0 is symmetric) gives C_4 kappa pi (1+xi^2)^2 m_i(xi), xi = cot Psi_a. For i = 4 it gives C_4 kappa pi (1+xi^2)^2 (m_4 * delta^{-1} tau(./delta))(xi), which differs from the expression with m_4 by at most K kappa delta (it vanishes for |xi| > 5).
So the sum over i is C_4 kappa e_1(Psi_a)(1+O(eta)) + O(K delta). The quadruples with a_i = a that are not distinct are at most 3N in number for each i (two coordinates coincide, and then the other two coincide as well); their contribution is at most 12 N . K N^{-2} delta^{-1} <= K delta by (S4).
The tan-clusters give C_4 kappa e_2(Psi_a)(1+O(eta)) + O(K delta) in the same way. This proves (5.2).

*Step 3: pairs.* Let r_a = g_a - e_a. If kappa and eta are <= 1/K and delta is small, then r_a in [1/2,3/2]. Let L = ceil(1/delta) and zeta_l(psi) = max( 1 - (L/pi) dist(psi, pi l/L + pi Z), 0 ), l in Z/L. Then sum_l zeta_l = 1, zeta_l(-psi) = zeta_{-l}(psi), int_{R/pi Z} zeta_l = pi/L, at most two zeta_l are non-zero at a point.
Let T_l = sum_{a in H} r_a zeta_l(Psi_a). By (S1), <zeta_l(Psi_a)>_a = (1+O(eta))/L + O(delta^8), so T_l >= N/(5L). By (5.2), (S2) and (S1) (applied to ee zeta_l >= 0, whose Lipschitz constant is <= K delta^{-2}),

  T_l/N = < g_a zeta_l(Psi_a) > - < ee(Psi_a) zeta_l(Psi_a) > + O( (K kappa eta + K delta)/L ) = (1/pi) int (gt - ee) zeta_l d psi + O( (K kappa eta + K delta)/L ).

Therefore (T_l - T_{-l})/N = (1/pi) int [ a(psi) - (ee(psi) - ee(-psi)) ] zeta_l(psi) d psi + O( (K kappa eta + K delta)/L ) = O( (vartheta kappa + K kappa eta + K delta)/L ), and

  | T_{-l}/T_l - 1 | <= omega_* := C ( vartheta kappa + K kappa eta + K delta ).

For a, b in H put v_ab = sum_l r_a zeta_l(Psi_a) r_b zeta_{-l}(Psi_b) (T_l T_{-l})^{-1/2}. Replacing l by -l we see v_ab = v_ba. Moreover v_ab <= (9/4) . 5L/N <= 12 L/N, and
sum_b v_ab = r_a sum_l zeta_l(Psi_a) (T_{-l}/T_l)^{1/2} = r_a + O(omega_\*). If v_ab != 0 then dist(Psi_a + Psi_b, pi Z) <= 2 pi/L <= 2 pi delta.
For a != b with v_ab > 0 we use the pair {a,b} with weight v_ab. By 1.5 (P) its energies are 1 and |res| <= 2 |sin(Psi_a+Psi_b)| <= 4 pi delta. The energy of all pairs at the site a is sum_{b != a} v_ab = r_a + O(omega_\* + L/N).

*Step 4: partners.* Let Ccal be the set of all clusters c used so far (distinct ordered quadruples of the two types, and pairs), with weights lambda_c > 0. By Steps 2 and 3,

  mu_a := sum_{c: a in S_c} lambda_c E_{c,a} = g_a + O(omega_* + delta) <= 2.     (5.3)

For c in Ccal let G_c be the set of all s in H, s != 0, with |sin(Psi_a+Psi_{a+s})| >= c_1 for all a in S_c. For fixed a, the function zeta(psi) = min( 1, max( 2 - |sin(Psi_a+psi)|/c_1, 0 ) ) is 1 if |sin(Psi_a+psi)| <= c_1 and 0 if |sin(Psi_a+psi)| >= 2c_1, so by (S1) the fraction of the s with
|sin(Psi_a+Psi_{a+s})| < c_1 is at most (1+eta)(2/pi) arcsin(2c_1) + delta^8 <= 4 c_1. As c has at most four sites, |G_c| >= (1 - 16 c_1) N - 1 >= N/2.

*Step 5: random selection.* Consider all pairs iota = (c,s), c in Ccal, s in G_c, with weight lambda_iota = lambda_c/|G_c|. As lambda_c <= max(12 L/N, K delta^{-1} N^{-2}), p_iota := n_1 lambda_iota <= 1. Select each iota independently with probability p_iota. The selected iota form the list. (R1), (R2), (R3) hold for all iota.
For a in H let Z_a = (1/n_1) sum E_{iota,a} over the selected iota with a in S_iota. E Z_a = mu_a <= 2. The summands are in [0,26/n_1] and the variance is at most 26 mu_a/n_1 <= 52/n_1; Bernstein's inequality gives P( |Z_a - mu_a| >= c'' ) <= 2 exp( -n_1 c''^2/200 ).
Let Y_a be the number of selected iota with a in S_iota or a+s_iota in S_iota. For given c and a at most 4 values of s satisfy a+s in S_c. As all energies are >= 1 and |S_c| >= 2, sum_c lambda_c <= (1/2) sum_a mu_a <= N. So
E Y_a <= n_1 ( mu_a + sum_c lambda_c . 4/(N/2) ) <= 10 n_1, and P( Y_a >= 20 n_1 ) <= exp(-10 n_1/3) by Chernoff's inequality.
As N ( 2 exp(-n_1 c''^2/200) + exp(-10 n_1/3) ) < 1, there is a selection with |Z_a - mu_a| <= c'' and Y_a <= 20 n_1 for all a in H. With (5.3) this gives (R4) and (R5). QED

## 6. One step of the iteration

**Proposition 6.1.** There are absolute constants C_1 >= 1, eta_* in (0,1) and C_5 >= 1 with the following property. Let X = Z x T^q with group H = F_2^q, d = dim X >= 1, f in V'(X), 0 < delta < 1 and 0 < A <= 1. Suppose

(a) | |f|^2 - 1 | <= delta on X;
(b) for all p in X, i_1 in H, psi_2,psi_3,psi_4 in R/2 pi Z: | < prod_{b=2}^4 k_A( psi_b - arg f(p+i_b) ) >\_{i_2+i_3+i_4=i_1} - prod_{b=2}^4 M(psi_b) | <= eta_\*;
(c) A >= C_5 delta^{1/3} and C_5 (d + log(1/delta))^{C_5} delta^{1/4} <= 1.

Then there are an integer m <= C_5 log(1/delta), a real function phi in C(T^m), |phi| <= 1, and f^+ in V'(X^+), X^+ = X x T^m x T (points (p,y',theta), group H^+ = H x F_2^m acting on (p,y')), such that

(i) | |f^+|^2 - 1 | <= delta/2 on X^+;
(ii) | f^+(p,y',theta) - f(p) e^{i A phi(y')} | <= delta^{1/4};
(iii) for all y' in T^m, s_1 in F_2^m and F: R^3 -> [-1,1] with Lipschitz constant <= delta^{-20}: | < F( phi(y'+s_2/2), phi(y'+s_3/2), phi(y'+s_4/2) ) >_{s_2+s_3+s_4=s_1} - int F(tau) k(tau_2) k(tau_3) k(tau_4) d tau | <= delta^{20}.

Proof. O() has absolute constants which do not depend on C_1; "delta is small" means that delta is smaller than a number that depends only on C_1, vartheta, eta_*; this follows from (c) if C_5 is large.

*6.1. The gadget.* Let G be the function of Lemma 2.1 with Lambda = delta^{-20}, eps = delta^{20}, m = the smallest integer >= C log(1/delta) for which this is allowed and 2^m >= delta^{-20}. Let phi = tanh G (see 2.3); this gives (iii). Put Xh = X x T^m, points ph = (p,y'), Hh = H x F_2^m, N = 2^{q+m} = |Hh|, D = dim Xh = d + m. Then log N + D <= C(d + log(1/delta)).
Means < > are taken over the orbits of Hh on Xh. Let

  f1(p,y') = f(p) e^{i A phi(y')},  f2 = (1 - C_1 delta) f1,  Psi = arg f1 (in R/2 pi Z), u = e^{i Psi}.

By 1.2 (c), (b), f1, f2 in V'(Xh). For the site a = (i,s) of the orbit of ph = (p,y') we have Psi(ph+a) = psi_i + A phi(y'+s/2) with psi_i = arg f(p+i), and |f2(ph+a)| = (1-C_1 delta)|f(p+i)| =: rho_i.

*6.2. Statistics.* Claim: at every ph the phases Psi_a = Psi(ph+a) satisfy (S1) of Section 5 with eta = (4 pi)^3 eta_\*. Let F be as in (S1). For fixed i_2,i_3,i_4 with sum i_1, (iii) applied to delta^4 F( psi_{i_2} + A tau_2, ... ) (Lipschitz constant <= delta^{-2}) shows that the mean of F over s_2+s_3+s_4 = s_1 is
int F(psi_{i_b} + A tau_b) prod k(tau_b) d tau + O(delta^{16}) = int_{(R/2 pi Z)^3} F(psi) prod_b k_A(psi_b - psi_{i_b}) d psi + O(delta^{16}). Now take the mean over i_2+i_3+i_4 = i_1 and use (b):
the result is int F(psi) prod M(psi_b) d psi + O\*(eta_\* int |F| d psi) + O(delta^{16}), where O\*(x) means a number of modulus at most x, and int |F| d psi <= (4 pi)^3 int |F| d mu^3 by (M1). This proves the claim.
In the same way, for functions F_i(psi) (i in H) on R/2 pi Z with |F_i| <= 2 and Lipschitz constant <= delta^{-3}:

  < F_i(Psi_a) >\_{a=(i,s)} = < int F_i(psi) k_A(psi - psi_i) d psi >_{i in H} + O(delta^{17}).     (6.1)

*6.3. The slow correction.* Let b = < (1-|f2|^2) sin 2Psi > / ( 2 < |f2| sin Psi sin 2Psi > ). By (S1) and (M4), <sin Psi sin 2Psi> = -1/8 + O(eta + delta^8), and |f2| = 1 + O(C_1 delta); so for small eta_* and delta the denominator is <= -1/5 and b is a continuous, real, Hh-invariant function on Xh.
We have 1 - |f2|^2 = 2 C_1 delta + O(delta) + O(C_1^2 delta^2), and |<sin 2Psi>| <= eta + delta^8 by (M3). So |b| <= C (C_1 eta + 1) delta + C C_1^2 delta^2 <= C delta, if C_1 eta <= 1 and delta is small. Put

  f3 = f2 + i b.  Then f3 in V'(Xh) by 1.2 (b), |f3 - u| <= C C_1 delta, and |f3|^2 = |f2|^2 + 2 b |f2| sin Psi + b^2.

Hence < (1-|f3|^2) sin 2Psi > = -b^2 <sin 2Psi>, by the choice of b. Let g = (1 - |f3|^2)/(2 C_1 delta), a real continuous function on Xh. At the site a = (i,s), g = g_i(Psi_a) with

  g_i(psi) = ( 1 - rho_i^2 - b^2 - 2 b rho_i sin psi )/(2 C_1 delta),  |g_i(psi) - 1| <= C/C_1,  |g_i'| <= C/C_1.

*6.4. The hypotheses of Section 5.* At a point ph let gt(psi) = pi sum_{j=0,1} < g_i(psi + j pi) k_A(psi + j pi - psi_i) >\_{i in H}, psi in R/pi Z. By (6.1), for pi-periodic zeta with |zeta| <= 1 and Lipschitz constant <= delta^{-2},
<g_a zeta(Psi_a)> = <int g_i zeta k_A(psi-psi_i) d psi>\_i + O(delta^{17}) = (1/pi) int_{R/pi Z} gt zeta d psi + O(delta^{17}). gt has Lipschitz constant <= C A^{-2} <= delta^{-1} by (c). Integrating (b) over psi_3, psi_4 we get |<k_A(psi-psi_i)>\_i - M(psi)| <= (2 pi)^2 eta_\*, so with (M2)
|gt - 1| <= C eta_\* + C/C_1. So (S2) holds with kappa = C_6 (eta_\* + 1/C_1), C_6 absolute. With zeta = sin 2psi: int gt sin 2psi d psi = pi <g sin 2Psi> + O(delta^{17}) = -(pi/(2C_1 delta)) b^2 <sin 2Psi> + O(delta^{17}), which is at most delta in modulus for C_1 large; this is (S3). (S4) holds by the choice of m.

*6.5. Choice of the constants.* Let C be the constant of Proposition 5.1. Take c'' = 1/(64 C_1). First choose the absolute constant vartheta in (0,1) with 4 C C_6 vartheta <= 1/64, then K = K(vartheta) as in Proposition 5.1, where we may take K >= 8 (then kappa, eta <= 1/K gives kappa, eta <= 1/8, as Section 5 requires), then C_1 so large that 2 C_6/C_1 <= 1/K (and as required above), then eta_* so small that eta_* <= 1/C_1, C_1 eta <= 1, eta <= 1/K and 2 C C_6 K eta <= 1/64, where eta = (4 pi)^3 eta_*.
Then kappa <= 2 C_6/C_1 <= 1/K, and the right side of (R5) is at most c'' + C( vartheta kappa + K kappa eta + K delta ) <= (1/C_1)(1/64 + 1/128 + 1/64) + C K delta <= 1/(16 C_1), if delta is small. n_1 = ceil(400 c''^{-2} log(4N)) <= C(C_1)(d + log(1/delta)), so n_1^{1/10} <= 1/delta by (c).
So for every ph in Xh Proposition 5.1 gives a finite list Lcal(ph) of items for the phases Psi(ph+a) and the target g(ph+a), a in Hh.

*6.6. Gluing.* Psi: Xh -> R/2 pi Z and g are uniformly continuous. Hence there is r in (0,1/8), independent of ph, such that (for this r and for every smaller one) the list Lcal(ph) has for all v with |v| <= r the following properties for the phases Psi(ph+a+v) and the target g(ph+a+v):
(R1') the cotangents (tangents) at the sites of cot-clusters (tan-clusters) are at most 6 in modulus, so all energies are <= 37; (R2') |res| <= 13 delta; (R3') |sin(Psi(ph+a+v)+Psi(ph+a+s_iota+v))| >= c_1/2 for a in S_iota; (R4) as before;
(R5') | (1/n_1) sum_{iota: a in S_iota} E_{iota,a} - g(ph+a+v) | <= 1/(12 C_1). (For (R5') note that by (R4) at most 20 n_1 items contribute at a site.)
The quotient Xh/Hh is a flat torus of dimension D. The points ph + a (a in Hh) have mutual distance >= 1/2, so the preimage of a ball of radius r in Xh/Hh is a disjoint union of balls of radius r. Take a triangulation of Xh/Hh with mesh < r (for instance the Kuhn triangulation of a fine cubic lattice), with vertices [ph_beta], and let chi_beta be the barycentric coordinate functions:
chi_beta >= 0 continuous, supported in the ball of radius r about [ph_beta], sum_beta chi_beta = 1, and at every point at most D+1 of the chi_beta are non-zero. We regard chi_beta as an Hh-invariant function on Xh.
For every beta and every item iota in Lcal(ph_beta) define a function A_{beta,iota} on Xh: for a in S_iota and |v| < r,

  A_{beta,iota}(ph_beta + a + v) = (C_1 delta/n_1)^{1/2} chi_beta^{1/2} . (the component at a of the cluster vector of 1.5 for the phases Psi(ph_beta + a' + v), a' in S_iota),

and A_{beta,iota} = 0 at all other points. This is a continuous function on Xh. Let alpha_iota be the pattern of the cluster; alpha_iota(0) = -1. S_{alpha_iota} only combines points of one orbit (with the same v). So S_{alpha_iota} A_{beta,iota} vanishes outside the set of the points ph_beta + a + v, a in S_iota, |v| < r, and, by 1.5 and (R2'),

  |A_{beta,iota}| <= 7 (C_1 delta/n_1)^{1/2},   |res(A_{beta,iota})| <= 13 delta (C_1 delta/n_1)^{1/2}.     (6.2)

Number the pairs j = (beta,iota) by 1,...,J, write A_j, s_j = s_iota, alpha_j. By (R4), for every point ph at most n_2 := 20 n_1 (D+1) indices j satisfy: ph or ph + s_j lies in the set where A_j or S_{alpha_j}A_j can be non-zero. By (R5'), at every point

  2 sum_j |A_j|^2 = 2 C_1 delta sum_beta chi_beta ( g + O*(1/(12 C_1)) ) = 2 C_1 delta g + O*(delta/6).      (6.3)

*6.7. The waves.* Let k_j = 5^j, A_j^# = conj(S_{alpha_j}A_j), B = sum_j ( A_j e(k_j theta) + A_j^# e(-k_j theta) ), and let R_r, r in Rcal, be the functions in (1.2). For r = 2k_j and for r = k_j ± k_{j'}, j > j', put s_r = s_j. Where R_r != 0, A_j or S_{alpha_j}A_j is non-zero, so |sin(Psi + Psi(.+s_r))| >= c_1/2 by (R3').
Let D_r be the function of Lemma 1.1 for R_r, s_r, c_1/2 and beta_r(chi) = -(-1)^{s_r.chi}, and

  E = sum_{r in Rcal} ( D_r e(r theta) + conj(S_{beta_r}D_r) e(-r theta) ),   f^+ = f3 + B + E.

By 1.2 (d), (a), f^+ in V'(X^+): the frequencies n_theta of f3, of the terms of B and of the terms of E are 0, ± k_j, ± r, which are all different by 1.4, and all patterns satisfy alpha(0) = -1.

*6.8. Estimates.* Put Q = n_2 (C_1 delta/n_1)^{1/2} = 20 (D+1) (C_1 n_1 delta)^{1/2}. At every point |B| <= sum_j (2|A_j| + |res(A_j)|) <= C Q. For r = 2k_j or k_j ± k_{j'}, |R_r| <= (|A_j|+|A_j^#|)(|A_{j'}|+|A_{j'}^#|) (with j'=j in the first case), and |D_r|, |S_{beta_r}D_r| <= ( |R_r(ph)| + |R_r(ph+s_j)| )/c_1.
For the terms at ph + s_j: only n_2 indices j are possible, and for each of them the sum over j' at the point ph + s_j has at most n_2 terms. So |E| <= C Q^2. Now

  |f^+|^2 = |f3|^2 + 2 Re(conj(u) B) + ( |B|^2 + 2 Re(conj(u) E) ) + 2 Re( conj(f3 - u)(B+E) ) + 2 Re(conj(B) E) + |E|^2.

By (1.1) and (6.2), |2 Re(conj(u)B)| <= 2 sum_j |res(A_j)| <= C delta Q. By (1.2) and Lemma 1.1, |B|^2 + 2 Re(conj(u)E) = sum_j ( |A_j|^2 + |A_j^#|^2 ), because 2 Re(conj(u)E) = sum_r 2 Re( [conj(u)D_r + u S_{beta_r}D_r] e(r theta) ) = - sum_r 2 Re(R_r e(r theta)).
This sum is 2 sum_j |A_j|^2 + O( sum_j |res(A_j)| (|A_j| + |res(A_j)|) ) = 2 sum_j |A_j|^2 + O(delta Q). The other terms are O( C_1 delta (Q+Q^2) + Q^3 + Q^4 ). With |f3|^2 = 1 - 2 C_1 delta g and (6.3),

  | |f^+|^2 - 1 | <= delta/6 + C C_1 ( delta Q + Q^3 ) (1 + Q).

Q <= C(C_1) (d + log(1/delta))^{3/2} delta^{1/2}; so by (c), with C_5 large, Q <= 1 and the last term is at most delta/6. This proves (i). Finally |f^+ - f1| <= |f3 - f1| + |B| + |E| <= C C_1 delta + C Q <= delta^{1/4}. QED

## 7. The theorem on the infinite torus

**Theorem A.** Let T^infinity be the product of countably many circles, with dual group Z^(infinity). There are continuous functions f, g: T^infinity -> S^1 with ghat(n) = fhat(n) or ghat(n) = -fhat(n) for every n in Z^(infinity), such that f is homotopic to e(x_1) and g is homotopic to e(-x_1).
More precisely f in V(T^infinity) and g = conj f.

Proof. Let C_1, eta_*, C_5 be as in Proposition 6.1. Let a_0 in (0,1/2] and delta_0 in (0,a_0^6] be small numbers to be fixed (first a_0, then delta_0), delta_j = 2^{-j} delta_0, A_j = a_0/j^2 (j >= 1). We construct tori X_j = Z_j x T^{q_j} with groups H_j = F_2^{q_j}, d_j = dim X_j, and f_j in V'(X_j), j = 0,1,2,..., such that

(H1) | |f_j|^2 - 1 | <= delta_j;
(H2) for all p in X_j, i_1 in H_j, psi_2,psi_3,psi_4: | < prod_{b=2}^4 k_{A_{j+1}}( psi_b - arg f_j(p+i_b) ) >\_{i_2+i_3+i_4=i_1} - prod_b M(psi_b) | <= eta_j, eta_j <= eta_\*;
(H3) d_j <= C_7 (j + 1 + log(1/delta_0))^2.

*Start.* Proposition 3.1 with A = A_1 = a_0 and lambda = delta_0 gives X_0 = T x T^{m_0}, f_0 and W_0, with eta_0 = C a_0 and d_0 = 1 + m_0 <= C log(1/delta_0).

*Step.* Suppose f_j is constructed. Apply Proposition 6.1 to f = f_j, delta = delta_j, A = A_{j+1}. Condition (b) is (H2). Condition (c) reads a_0/(j+1)^2 >= C_5 delta_0^{1/3} 2^{-j/3} and C_5 (d_j + j + log(1/delta_0))^{C_5} 2^{-j/4} delta_0^{1/4} <= 1; by (H3) both hold for all j >= 0 if delta_0 is small enough in terms of a_0.
Let X_{j+1} = X_j^+ and f_{j+1} = f_j^+; the new variables are y' in T^{m_{j+1}}, m_{j+1} <= C_5 log(1/delta_j), and theta. (H1) holds for j+1 by (i), and d_{j+1} = d_j + m_{j+1} + 1 gives (H3) if C_7 is large enough.

*(H2) for j+1.* Let A' = A_{j+2}, A = A_{j+1}; A' <= A <= 4A'. By (ii) and (H1), at the point P = (p,y',theta) and the site a = (i,s), arg f_{j+1}(P+a) = psi_i + A phi(y'+s/2) + O(delta_j^{1/4}) mod 2 pi, psi_i = arg f_j(p+i).
Since prod_b k_{A'}(psi_b - .) is bounded by C A'^{-3} and has Lipschitz constant <= C A'^{-4}, we may replace arg f_{j+1} by psi_i + A phi(y'+s/2) in (H2) with an error O(A'^{-4} delta_j^{1/4}). For fixed i_2,i_3,i_4 the mean over s_2+s_3+s_4 = s_1 is by (iii), applied to the function
c A'^3 prod_b k_{A'}(psi_b - psi_{i_b} - A tau_b) of tau (Lipschitz constant <= C A/A' <= C), equal to prod_b int k_{A'}(psi_b - psi_{i_b} - A tau) k(tau) d tau + O(A'^{-3} delta_j^{20}) = prod_b (k_{A'} * k_A)(psi_b - psi_{i_b}) + O(A'^{-3} delta_j^{20}).
The mean over i_2+i_3+i_4 = i_1 of the last product is, by (H2) for j,

  int int int prod_b k_{A'}(psi_b - psi'\_b) < prod_b k_A(psi'\_b - psi_{i_b}) > d psi'\_2 d psi'\_3 d psi'\_4 = prod_b (k_{A'} \* M)(psi_b) + O\*(eta_j) = prod_b M(psi_b) + O(A') + O\*(eta_j),

where O*(eta_j) is at most eta_j in modulus, since the k_{A'} are probability densities. So (H2) holds for j+1 with

  eta_{j+1} = eta_j + C A_{j+2} + C A_{j+2}^{-4} delta_j^{1/4}.

Summing up, eta_j <= C a_0 + C sum_i A_{i+2}^{-4} delta_i^{1/4} <= C' a_0 + C'(a_0) delta_0^{1/4} for all j. We choose first a_0 and then delta_0 so small that this is <= eta_* and that also 4 a_0 + C delta_0^{1/4} <= 1/2 (this is used for the limit below). So the construction can be carried out for all j.

*Limit.* We regard all f_j as functions on T^infinity (the coordinates of X_j are the first d_j coordinates; x is the first one). By (ii), |f_{j+1} - f_j| <= 2 |e^{i A_{j+1} phi} - 1| + delta_j^{1/4} <= 2 A_{j+1} + delta_j^{1/4}. The sum over j is at most 4 a_0 + C delta_0^{1/4} <= 1/2.
So f_j converges uniformly to a continuous function f on T^infinity; |f| = 1 by (H1); |f - W_0| <= 1/2 + delta_0 < 1, so f conj(W_0) has values in {|z-1| < 1} and f is homotopic to W_0, that is, to e(x) (Proposition 3.1 (iii)).
f_j in V(X_j) is contained in V(T^infinity) (put S = +1 at the characters that do not factor through X_j), so f in V(T^infinity) by Lemma 0.3. With g = conj f, Lemma 0.1 gives ghat(n) = ± fhat(n) for all n, and g is homotopic to e(-x). QED

**Remark 7.1.** The statement is not a formal consequence of a symmetry. If S is of the simple form S(n) = (-1)^{s.n} with a homomorphism n -> s.n mod 2, then conj f = Sf means conj f(x) = f(x+s/2), and this is homotopic to f since the torus is connected; so f is homotopic to a constant. (On a disconnected group like T x Z/2Z such a trivial example exists: f(x,0) = e(x), f(x,1) = e(-x).)

**Corollary B (almost periodic functions on the line).** Let omega_1, omega_2, ... be real numbers that are linearly independent over Q. There are Bohr almost periodic functions F, G: R -> S^1 whose Bohr-Fourier coefficients satisfy Ghat(lambda) = Fhat(lambda) or Ghat(lambda) = -Fhat(lambda) for every real lambda, with

  F(t) = exp( 2 pi i (omega_1 t + h(t)) ),  G(t) = exp( -2 pi i (omega_1 t + h(t)) ),  h real and Bohr almost periodic.

So F and G have the mean motions 2 pi omega_1 and -2 pi omega_1.
Proof. Let f be as in Theorem A and F(t) = f(omega_1 t, omega_2 t, ...), G = conj F. F is the uniform limit of trigonometric polynomials, so it is almost periodic. For a trigonometric polynomial P on T^infinity the mean value of P(omega_1 t, omega_2 t, ...) e(-lambda t) is Phat(n) if lambda = sum n_i omega_i with n in Z^(infinity) (n is unique), and 0 if lambda is not of this form.
By uniform approximation Fhat(lambda) = fhat(n) and Ghat(lambda) = ghat(n) in the first case and both are 0 in the second case. The function f(x) e(-x_1) is homotopic to 1 on T^infinity, so it is e(h~(x)) with a continuous real h~; put h(t) = h~(omega_1 t, omega_2 t, ...). QED

**Corollary C (near solutions on the circle).** For every delta > 0 there is a trigonometric polynomial P on T with P in V(T), | |P| - 1 | <= delta and winding number 1. So P and conj P have coefficients that agree up to signs at every integer frequency, and their winding numbers are 1 and -1.
Proof. Let 0 < delta <= 1/4 and let f be as in Theorem A. The Fejer means of f (products of Fejer kernels in the first J variables, integration over the others) converge uniformly to f, and they are in V(T^infinity), because the multiplier of a Fejer kernel is real and even, so that it commutes with S and with complex conjugation.
So there is a trigonometric polynomial Q on some T^J, Q in V(T^J), with |Q - f| <= delta. Let R be larger than all |n_i| for n in spec(Q), and P(t) = Q(t, 3R t, (3R)^2 t, ..., (3R)^{J-1} t). The map n -> sum_i n_i (3R)^{i-1} is injective on {|n_i| <= R}; so Phat(sum n_i (3R)^{i-1}) = Qhat(n), and P in V(T).
As |Q| >= 3/4 and |Q - f| <= 1/4, Q/|Q| is homotopic to e(x_1), so wind(P) = 1. QED

**Remark 7.2.** *For the polynomials P of this proof there is no modulus of continuity that is uniform in delta.* (A uniform modulus of continuity for some choice of P would give, by the Arzela-Ascoli theorem and Lemma 0.3, a positive answer to the question for T.)
Proof. f depends on x_2, the first coordinate of y in T^{m_0}: for x outside [0,eps_1] we have W_0(x,y+e_1/2) = w(1-u(y)) = conj w(u(y)) = conj W_0(x,y), and by Lemma 2.1 there is y with |Im w(u(y))| >= 0.9 (delta_0 is small). As |f - W_0| <= 1/2 + delta_0, the values of f at two points over (x,y) and (x,y+e_1/2) with the same other coordinates differ by at least 1.8 - 1 - 2 delta_0 > 0. So there is p in T^infinity with f(p + e_2/2) != f(p), where e_2 is the unit vector of the coordinate x_2.
By Lemma 8.4 the degree of Q in x_1, and so also the number R in the proof of Corollary C, tends to infinity as delta -> 0. For large R there is t such that (t, 3R t, (3R)^2 t, ...) is as close to p as we like in any fixed finite number of coordinates. Let k be the integer nearest to 3R/2 and h = k/(3R)^2. If we pass from t to t+h, the first coordinate changes by at most 1/(3R), the second one by k/(3R) = 1/2 + O(1/R), and all others by integers. So P(t+h) - P(t) -> f(p + e_2/2) - f(p) != 0, while h -> 0. QED

**Remark 7.3 (a direct proof of Corollary C on T).** Corollary C does not need Theorem A. Let w be as in (M5), t = t(x) as in the proof of Proposition 3.1, W(x) = w(t(x)), H = W - 1 and H' = H - int H dx. For signs S(n) = S(-n), n >= 1, let Scal be the multiplier S on the functions with mean 0, and P_0 = 1 + H' + Scal conj H'.
Scal commutes with conj and Scal^2 = 1, so conj(H' + Scal conj H') = Scal(H' + Scal conj H'), and the constant 1 is real. So P_0 in V(T), with S(0) = +1. Moreover P_0 - W = - int H dx + Scal conj H' and |int H dx| <= 2 eps_1. By Hoeffding's inequality and (3.1) (without the variable y), as in the proof of Proposition 3.1, there are signs with sup |Scal conj H'| <= C (eps_1 log(2/eps_1))^{1/2}. So P_0 -> W uniformly as eps_1 -> 0. A Fejer mean of P_0 of high order is a trigonometric polynomial in V(T) as close to P_0 as we like, and its winding number is wind(W) = 1. QED

## 8. Why the proof does not transfer to the circle

**8.1. The substitution.** To pass from T^infinity to T one would put F(t) = f(M_1 t, M_2 t, ...) with integers M_i. If f has finite spectrum, the coefficient of F at k is the sum of fhat(n) over all n with n.M = k; in general this holds for the Fejer means of f, and one passes to the limit. So if n -> n.M is injective on spec(f), then F in V(T) and wind(F) = M_1 (use Lemma 0.3). In the proof of Corollary C this is used for a Fejer mean Q of f, with a sequence M that depends on Q. For the limit f, or for all stages f_j with one fixed sequence M, injectivity fails if the radii r = r_j of 6.6 tend to 0, which we may assume (Lemma 8.3).

The characters (..., n_i, n_{i+1}, ...) and (..., n_i + M_{i+1}/M_i, n_{i+1} - 1, ...) have the same image if M_i divides M_{i+1}, and their parities in the coordinate i+1, on which the patterns of Section 1 depend, are different. If for every i the degree in the variable number i had a bound for all later stages, one could choose the ratios M_{i+1}/M_i once and for all. The construction gives no such bound: the amplitudes A_{beta,iota} are cut off with functions chi_beta on a fine triangulation of the whole orbit torus, the old variables included, so they are not even trigonometric polynomials in an old variable (one can approximate by polynomials inside V', but the degrees grow). For the variable x_1 no construction has such a bound (Lemma 8.4).

This is the point where the argument of this text stops. I do not know whether injectivity can be obtained with another choice of the amplitudes. (The construction in `INDEPENDENT-PROOF.md` is different: there the variables are merged at stages where the function is a trigonometric polynomial, and the patterns live on cyclic groups of translations which exist on T itself.)

**Lemma 8.1 (orbit patterns and substitutions).** Let M in Z^D, let ell(n) = n.M, and let S: Z^D -> {+1,-1} depend only on n mod 2. If S = S' o ell for a function S' on ell(Z^D), then S is constant or S(n) = c (-1)^{ell(n)/m}, where m is the positive generator of ell(Z^D) and c is a sign.
Proof. If M = 0, S is constant. Otherwise ell/m: Z^D -> Z is onto. If ell(n)/m and ell(n')/m have the same parity, choose h in Z^D with ell(h)/m = (ell(n)-ell(n'))/(2m). Then n and n' + 2h have the same image under ell, so S(n) = S(n'+2h) = S(n'). So S depends only on the parity of ell(n)/m. QED

So a pattern on F_2^q which is not of this simple form (for instance the pattern of a 4-cluster) is never compatible with a substitution on all of Z^D; the compatibility has to come from a restriction of the spectrum. For F in V(T) with the remaining simple patterns, conj F is a translate of F up to a sign, and the winding number is 0.

**Lemma 8.2 (price of a small defect).** Let F in V(T) be C^1 without zeros, F = |F| e^{i theta}. Then

  int_T |F|^2 theta' dt = 0,  so  2 pi |wind(F)| <= sup | 1 - |F|^2 | . int_T |theta'| dt.

Proof. |Fhat(-n)| = |Fhat(n)| for all n, so int Im(conj(F) F') dt = 2 pi sum_n n |Fhat(n)|^2 = 0, and Im(conj(F) F') = |F|^2 theta'. Hence int (1-|F|^2) theta' dt = int theta' dt = 2 pi wind(F). QED

So polynomials P as in Corollary C (delta < 1) satisfy int |theta'| >= 2 pi/(3 delta): their Lipschitz constants are not bounded as delta -> 0. This alone does not exclude a common modulus of continuity for a suitable choice of the polynomials; for the polynomials constructed in the proof of Corollary C there is none (Remark 7.2).

**Lemma 8.3 (injectivity fails).** Suppose that the radii r = r_j of 6.6 tend to 0 in the construction of Theorem A. Let M = (M_1, M_2, ...) be any sequence of integers. Then n -> n.M is not injective on spec(f), and for all large i it is not injective on spec(f_i).
Proof. (1) Let q be continuous on T^infinity and let n -> n.M be injective on spec(q). Then int_0^1 |q(x + tM)|^2 dt = ||q||\_2^2 for EVERY x in T^infinity. For the Fejer means of q this is Parseval's identity, because the integers n.M, n in spec(q), are distinct; pass to the limit. So if q != 0, then every curve {x + tM : t in T} meets the support of q.
(2) Fix j and one amplitude A = A_{beta,iota} != 0 of the step from f_j to f_{j+1}, with carrier k. Let mean(F) be the average of F over the orbits of H_{j+1}. Let q be the part of f - mean(f) that has frequency k in the variable theta of this step and frequency 0 in the variables theta of all later steps. In every later step (from f_i to f_{i+1}, i > j) B + E has only non-zero frequencies in the new variable theta; the function b is invariant under a group that contains H_{j+1}; and the factor (1 - C_1 delta_i) e^{i A_{i+1} phi_{i+1}} depends only on the new variables y', on which H_{j+1} does not act. Hence q = c e^{i rho} (A - mean(A)) e(k theta) with a number c > 0 and a real function rho. On every orbit A is non-zero on at most four points, and the orbits are larger. So A is not invariant, and q != 0.
(3) In the first two coordinates (x_1,x_2) = (x,y_1) the support of q lies over two discs of radius r_j with centres z and z + (0,1/2). If M_1 = M_2 = 0, some curve {x + tM} misses the support of q. Otherwise let g_0 be the greatest common divisor of M_1 and M_2. The character (M_2 x_1 - M_1 x_2)/g_0 is constant on every curve {x + tM}, and it maps the two discs into two arcs of total length at most 4 r_j (M_1^2 + M_2^2)^{1/2}/g_0. If j is large, this number is < 1, and some curve {x + tM} misses the support of q. By (1), n -> n.M is not injective on spec(q), and spec(q) is a subset of spec(f). The same proof works for f_i, i > j. QED

**Lemma 8.4 (degree in x_i).** Let F in V(T^J) be a trigonometric polynomial with | |F|^2 - 1 | <= delta <= 1/2, and let F/|F| be homotopic to e(n.x) with n_i != 0. Then the degree of F in x_i is at least |n_i|/(3^{1/2} delta).
Proof. Write F = |F| e^{ia}. Then d_i a = Im(conj(F) d_i F)/|F|^2 is continuous and has the integral 2 pi n_i. As |Fhat(-m)| = |Fhat(m)|, int |F|^2 d_i a = 2 pi sum_m m_i |Fhat(m)|^2 = 0. Let R be the degree of F in x_i. By Bernstein's inequality in L^2 (that is, Parseval's identity),

  2 pi |n_i| = | int (1 - |F|^2) d_i a | <= delta int |d_i F|/|F| <= delta (1-delta)^{-1/2} . 2 pi R (1+delta)^{1/2} <= 2 pi 3^{1/2} delta R. QED

(Lemmas 8.3 and 8.4 and their proofs were supplied by the referee of version 1.)

## 9. Two facts on single waves on the circle

Let K be odd and let Hcal be the real vector space of all P: Z_K -> C with P(-x) = conj P(x), that is, with real Fourier coefficients. Let v: Z_K -> S^1 with v(-x) = conj v(x). In the coordinates Phat, multiplication by v is a real orthogonal K x K matrix V. (For a map f = e^{i theta} with theta odd and v = e^{-2 i theta}, the equation Lambda V P = P with a diagonal sign matrix Lambda is the condition that a wave with amplitude P and sign pattern S = -Lambda on a fresh carrier has no first-order effect on |f|: with u = f the condition conj(u) P + u S P = 0 reads S P = - v P.)

**Lemma 9.1.** For every eps in {+1,-1}^K there is p in R^K, p_k >= 0, |p|_2 = 1, with |V(eps p)|_k = p_k for all k. Hence P := eps p solves Lambda V P = P for some diagonal sign matrix Lambda.
Proof. T p = ( |(V(eps p))_k| )_k is continuous and maps the compact set {p >= 0, |p|_2 = 1} into itself, since V is orthogonal. This set is homeomorphic to a closed ball of dimension K-1, so Brouwer's theorem gives p with Tp = p. Then |(VP)_k| = |P_k| for all k, and Lambda_k can be chosen with Lambda_k (VP)_k = P_k. QED

**Lemma 9.2.** Let p_0 in R^K have only positive coordinates and p_{n+1} = (p_n + T p_n)/2. Then p_n converges to a vector p != 0 with p >= 0 and Tp = p.
Proof. T is defined on R^K and |Tp - Tq|_2 <= |V(eps(p-q))|_2 = |p-q|_2. T has the fixed point 0, so by the Krasnoselskii-Mann theorem for nonexpansive maps in finite dimension p_n converges to a fixed point p of T, and p = Tp >= 0. Let p* be a fixed point from Lemma 9.1. Then
<Tq, p*> = <|V(eps q)|, |V(eps p*)|> >= <V(eps q), V(eps p*)> = <q, p*> for all q. So <p_n, p*> does not decrease, and <p, p*> >= <p_0, p*> > 0. QED

(Numerical observation, not used and not proved; program brouwer.py. Let theta(x) = 2 pi x + sum_m c_m sin(2 pi m x) with (c_m) = (0), (1.5), (2,1) or (3,1,0.7), and K = 31, 101 or 301. For a random point x_0 and a random phase beta let eps_k be the sign of the k-th Fourier coefficient of the function that is e^{i beta} at x_0, e^{-i beta} at -x_0 and 0 elsewhere. The approximate solution of Lemma 9.2 (relative residual at most 3e-4, the iteration was stopped after 40000 steps) had between 16 and 98 percent of its mean-square mass at ± x_0 in the 48 runs, four for each choice.)

## 10. What this does and does not settle

* Settled here, subject to checking by others: the analogue of the question on T^infinity (yes), the analogue for Bohr almost periodic functions on R (yes), and approximate solutions on T for every fixed delta > 0.
* Not settled here: the question for T itself (it is settled in `NOTE-SIGN-PARTNERS.md` and `INDEPENDENT-PROOF.md`). Theorem A implies nothing for T, for the reason in Section 8. The text contains no evidence for the answer "no".
* The proof gives continuity only. No modulus of continuity for f is stated or claimed.

**What is due to others.** The question is due to Bourgain and Kozma [BK, Introduction]: they prove that there are continuous f, g: T -> S^1 with |fhat(n)| = |ghat(n)| for all n and different winding numbers, and they ask whether one can strengthen this to fhat(n) = ± ghat(n). Tao and Zou [TZ] determine the exact regularity thresholds for the statement with moduli; in their example fhat(n) = ghat(n) for n outside 6Z, and only the moduli agree on 6Z. Eriksson [E, Theorem 2] has different winding numbers with arbitrary signs outside a sparse set of frequencies and non-real phases on this set. The inequalities of Hoeffding, McDiarmid, Bernstein and Chernoff, Brouwer's theorem and the Krasnoselskii-Mann theorem are standard.
**What seems to be new.** Theorem A and Corollary B and their proofs. Corollary C is close to known material: Bourgain and Kozma start their proof with trigonometric polynomials f_1, g_1 on T with g_1^(n) = ± f_1^(n) for all n, winding numbers 1 and 0, and moduli as close to 1 as one likes [BK, Proof of the theorem]. Corollary C has g = conj f in addition. It also has a direct proof on T, which uses only the first half of the proof of Proposition 3.1 (Remark 7.3). I have not made a systematic search of the literature. The referee of version 1 made about 50 arXiv queries and web searches (up to 30 December 2026) and found nothing on T^infinity or on almost periodic functions; this does not prove novelty.
**Bibliography** (read at the places cited).
[BK] J. Bourgain, G. Kozma, One cannot hear the winding number, J. Eur. Math. Soc. 9 (2007), 637-658; read as arXiv:math/0612192v1 (7 December 2006).
[TZ] H. Tao, W. Zou, Sharp regularity thresholds for determining the winding number from Fourier moduli, arXiv:2612.23661v1 (15 December 2026); not refereed.
[E] L. Eriksson, Sparse phase exceptions and the winding number, AIRR record ARR-2026-661T1SYYZ48Q8VYP, version 1 (14 December 2026); not refereed; used only for comparison.
**Checks.** The algebra of one step and Lemma 4.1 were tested numerically (programs sim_step.py, sim_exact.py, check_lemmaC.py in `checks/infinite-torus`, and brouwer.py for Section 9). Version 1 was read completely by one referee (an AI system), who found no gap in Theorem A and Corollaries B and C; the ten findings of this report are carried out in this version.

## Changes from version 1

Version 1 is the text of 30 December 2026, 13:13 UTC (55656 bytes, sha256 3f0515a0318d...). No statement of a theorem, proposition, corollary or lemma of version 1 was changed, apart from the added hypothesis d >= 1 in Proposition 6.1, and no proof was changed in substance. The numbers are those of the findings in the referee's report.

1. Credit for Corollary C to Bourgain and Kozma (head of the text, Section 10); a direct proof of Corollary C (Remark 7.3).
2. New Lemma 8.3 with proof: the substitution is not injective on spec(f). In 6.6 it is said that r may be decreased.
3. New Lemma 8.4 with proof: lower bound for the degree in x_i. The sentences on degrees in 8.1 are corrected.
4. 8.1: the formula for the coefficients of F is stated for finite spectrum and for Fejer means.
5. 8.1: Corollary C is proved for a Fejer mean of f, not for a stage f_j.
6. Remark 7.2: the modulus of continuity of the polynomials in the proof of Corollary C is not bounded, now with proof; the sentence after Lemma 8.2 is corrected.
7. Bibliography with numbers, versions and dates.
8. The programs are supplied; the numerical observation in Section 9 is specified.
9. Status paragraph: a positive answer for T implies Theorem A.
10. Small points: K >= 8 in 6.5; d >= 1 in Proposition 6.1; the condition 4 a_0 + C delta_0^{1/4} <= 1/2 is listed with the choice of a_0 and delta_0; delta < 1 after Lemma 8.2; mean motions 2 pi omega_1 in the head; the sign pattern -Lambda in Section 9; new names for the cut-off function and for the two parts of a in Section 5, Step 1.
