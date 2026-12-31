# Part E: TeX lines 6106-7715 (Sections 11 and 12) of X. Chen, hexagon:2612.07792v1

Auditor E, 29 December 2026 (started 16:11 UTC). Source: `refs/P152/NLS-Escape-Xi-Chen.tex`; "l." = TeX line of that file.
What was read: all 9,199 lines of the TeX file were opened at least once, my own lines (6106-7715) four times. Only my own lines were
checked step by step. The other parts were read for the definitions and for the statements that Sections 11-12 use; what I re-derived there
is said in Section 3. AI audit; no human has checked it. Scripts and outputs are in `part-E-scripts/` (exact arithmetic unless marked "numerical").

## 0. Verdict

**CHECKED, NO GAP**, conditional on the statements of the other parts listed in Section 3(i), which I used exactly in the form quoted there.
Section 5 has nine remarks on wording; none changes a statement.

| Question of the assignment | Answer |
|---|---|
| Is the exterior equation controlled for all heights and all times of the half-line? | Yes. The equation is solved **backward from infinity**. The weight M=e^{E_1}W_lD has logarithmic derivative >= mu, with mu>=c/T_n and mu>=c/T_l at every finite grade l. Every term of the equation that is not o(mu) is one of two listed types: exchange pairs of donor heights (B_d), paid by the extra weight Z on finite blocks, and glancing pairs (B_g), removed by a change of variables. The paper does not say that growing directions are absent; it says that they are not excited, because the data are given at infinity. |
| Is there an unlisted resonance? | I found none. The list of exceptions comes from Prop. ar:testsprop(iii) (part B). I checked its algebraic core independently and exactly (Section 7, item 7): among all connected combinations of at most 4 rows with multipliers up to 2, 3 rows with multipliers up to 5, 2 rows up to 40 and 1 row up to 300 (30.8 million cases), the only identically solvable cases are the listed ones. |
| Is the map well defined, continuous, and a self-map of a compact convex set? | Yes (E10-E13). The topology is local uniform convergence of each coordinate and convergence of each control. |
| Does a fixed point give a smooth solution of the original equation? | Yes (E14, E15), on [0,infinity) from the construction and on the whole line by global well-posedness for smooth data. |
| Does Theorem 1 (i)-(iii) follow? | Yes (E16-E22). In particular log\|\|u(t)\|\|_{H^s}/log t -> s-1 for **every** s>1 with the same solution, because all weights grow faster than every power. |

Notation: R=R_n=2^{n/2}, g_n=e^{-n/F(n)}, T_n=R_n/g_n, b=b(t) with T_b=t, n=floor(b), T=T_n, E=C_E b F(b), E_1=E+min(t/T_{n_0},1), t_n^+=6T_n/5,
grade l=2v_2(y) (infinity on the axis; all finite grades are >=n_0 by l.1389-1392), W_l=exp((t/T_l-B_0)\_+), D(t,k) the spatial weight (we:phi) l.4822, M=e^{E_1}W_lD,
mu=E_1'+1_{t/T_l>B_0}/T_l, Z=e^{theta} on the blocks, *M*=ZM (script M in the paper), N=(b^inf+H+c,w^s) the nominal list, v the exterior variable, X=N+v.
eps, eps_0, eps_\* are the three fixed amplitudes. All o(1) are for n_0->infinity, uniform on the trial set.

## 1. Statement by statement

### Section 11 (l.6106-7137)

| no. | lines | claim (short) | uses | verdict |
|---|---|---|---|---|
| E1 | 6106-6152, (ex:linear) 6114, (ex:matrix) 6125 | linear boundary problem v'=Pi F'(t,N)Pi v+f_v between entries, final values prescribed at entries, decay at infinity; in complex form i v'=Av+B conj v with A Hermitian, B symmetric; relative norm [C]=\|\|mu^{-1/2}*M*C*M*^{-1}mu^{-1/2}\|\| | (we:map) 5089, (no:extforce) 5996 | OK. The rotations are frozen, so F' is i times the second derivative of a real function; A=d_{conj v}d_v, B=d_{conj v}d_{conj v} of it. The large kinetic terms are removed exactly by the rotation, also for the axial shifts (we:phi0). |
| E2 | 6154-6166 | transverse nominal letters outside the active step (T_n<=t<=t_n^+) have W_l-weighted absolute sum <=Ce^{-nF(n)/2} | (mo:tail) 1435, (mo:wait) 1423, 6T_j/5<T_{j+1} | OK. Past steps carry e^{-E}W_l^{-1}, later steps exp(-min(L_j,1.4E))<=e^{-nF(n)}; the number of sites is polynomial at each step. |
| E3 | 6168-6193 | glancing pairs (x,0),(p,y), x=xi_h, y=+-Y_h, \|p\|<=R^{1/2}: both ends exterior, outside all blocks, D=W_l=1, mu=E_1' there; B_g = part of B with exactly one nominal transverse letter, unconjugated, at h | (ge:block) 1141, distinctness 2540, block sites have \|x\|~\|y\| | OK. A class at height y has first coordinate ~R, so (p,y) is no class; x is no horizontal class. |
| E4 | 6195-6255, (ex:danger) 6201, (ex:Zprop) 6232 | weight Z=e^{theta} on the blocks, theta'=8d while the exchange coupling acts, then decreasing at rate E_1'/8: 1<=Z<=e^{E/10}; Z>1 only for n/3<=j<=2n; d_t log(ZM)>=mu/2+8d | (mo:gain) 1367, (mo:derivativeE) 1397, (we:phi) 4822 | OK, Section 2.1. Needs C_E>80C_2 (upper bound) and C_E>64C_2 (return to 1; 128C_2 with the cruder bound of the text); the text takes C_E>1000(C_2+1). |
| E5 | 6257-6489, Lemma ex:split, (ex:small) 6269, (ex:A0) 6274 | B=B_g+B_d+B_s; \|\|B_d\|\|<=d on each block, B_d commutes with *M*; [B_s]=o(1); commutators of A and A_0 with *M* are o(mu); \|\|*M*(A-A_0)*M*^{-1}\|\|+\|\|B_g\|\|<=R^{-1+o(1)} | E5a-E5g | OK |
| E5a | 6284-6301 | commutator with W <= Ce^{-.9E} | the minimum of the grades in a signed height sum is attained twice; (mo:tail) | OK. Ratio of W at the two ends <= product of the nominal weights. If no letter of index <n occurs, the two grades agree, or both are >=n-O(1) and then W=1 on the whole cell t<=T_{n+1} if B_0 is large. |
| E5b | 6303-6314 | commutator with D <= R^{-C_*/5} | (we:Dprod) 4838, (we:shift) 4847, Lemma we:basic (far tail) | OK; it is o(1/T) because C_*>5. |
| E5c | 6316-6333 | commutator with Z <= e^{-.7E} | rule 3 of Section 10.1 (5314-5330, from test (ii)), (no:discard) 5244 | OK. Every retained entry with a marked site of a block stays in that block, for A and for B; the discarded ones carry e^{-nF^5} or e^{-E}, against a ratio of Z of at most e^{E/10}; polynomially many marked sites. |
| E5d | 6344-6410 | the purely axial part of B is o(mu) | (co:bounds) 4102, (ca:delta) 3859, remainder e^{-cl^{3/2}}, Prop. ar:testsprop(iii) 2568 | OK, Section 2.2. |
| E5e | 6412-6454 | the part of B with one or two nominal transverse letters is B_g + exchange pairs + o(mu) | the same | OK, Section 2.3. |
| E5f | 6455-6488, (ex:entry) 6460 | entries on exchange pairs are <=(C/T_n)\|f_e^0x_h^0\|+o(1/T_n); B_d has row and column sums <=d with a fixed C_1 | Prop. co:row for interchanged heights 4140, (co:time) 4760, (mo:row) 1228 | OK. The sum of the kinetic energies is unchanged by the exchange, so the carrier phase is the same; bounded incidence. Both ends lie in the same block, W=D=1 there while the head is active. |
| E5g | 6335-6342, (ex:A0) | A-A_0 and B_g are R^{-1+o(1)} | (we:ws) 5115 | OK (each term has a nominal transverse letter). |
| E6 | 6491-6535, (ex:defect) 6503, (ex:phdefect) 6519 | the nominal axial list z solves the axial equation up to R^{-.7} in A^1; the field W=Psi(z) up to r with \|\|r\|\|_{A^1}<=R^{-.65} | (we:Hdot) 5004, (we:c) 5027, (we:moment) 4963, (tu:tw) 3069, (ax:moment) 7769 | OK. The errors are R^{-.8} (H'), R^{-2.5+.1+o(1)} (c', first moment, probe included), e^{-E}n^C (actions of X against actions of N). r=i dPsi[z'-Z_0]. |
| E7 | 6537-6682, Lemma ex:primitive, (ex:G) 6544 to (ex:F) 6608 | a function G with \|\|G\|\|\_A<=R^{.12}, \|\|G\|\|\_{A^1}<=R^{.24}, (i d_t-D^2-V)G=W+O_A(R^{-.002}) | probe amplitude (B) 1898-1901, terminal private class (A, D) 1316-1319, (we:respond) 4990, (tu:tw), vacant column 8544 | OK, Section 2.4. (ex:F) also checked in exact rational arithmetic for random W. |
| E8 | 6684-6969, Prop. ex:glance, (ex:Ksize) 6700, (ex:Kres) 6704 | symmetric K on the glancing pairs, \|\|K\|\|<=R^{-.85}, \|\|*M*(iK'-AK-K conj A-B_g)*M*^{-1}\|\|<=R^{-1-.0005}, K commutes with *M* and mu, sum of the jumps o(1) | Prop. ca:nf 3845, consequence 4067-4078 with exponent .98, (ax:vac) 8544, E5, E7 | OK, Section 2.5 |
| E8a | 6711-6764, (ex:Hphys) 6720, (ex:conjugate) 6745, (ex:intertwine) 6759 | i dS[Z_0]+S H^c=H^p S on the axis, and its version along the trial with error R^{-.7} | Prop. ca:nf | OK. Signs of H^p rechecked from i u_t=D^2u+(\|u\|^2-2M)u; identity checked exactly. |
| E8b | 6766-6818, (ex:resug) 6784, (ex:column) 6811 | S dH^c[u]g = dH^p[u]Sg-(i d_t-H^p)(dS[u]g)+O(R^{-1.5}) | (we:wdot) 5005, (tu:tw) | OK, exact identity checked. |
| E8c | 6820-6855, (ex:lift) 6822, (ex:physsource) 6846 | dH^p[u]Sg = alpha e^{-iy^2t}(2W,-2conj W)+O(R^{-1.15}) | (ax:vac) with K_o=2+R^{.2} | OK. |
| E8d | 6857-6911, (ex:Kprime) 6907 | J_h=alpha e^{-iy^2t}(psi,omega) solves this up to R^{-1-.0015}; K'_h=S^{-1}(J_h-dS[u]g) | E7 | OK; residual checked exactly, all exponents recomputed. |
| E8e | 6913-6961 | restriction to the upper component and \|p\|<=R^{1/2}; K=K_1+K_1^t; A instead of A_0 | (ca:star), E5 | OK. K_1 conj(A_0)=0 and A_0K_1^t=0 because A_0 vanishes on the axis; transposition gives the other half. |
| E8f | 6963-6968 | O(C_*+1) jumps per cell, each <=CR_n^{-.85} | entry times 1400-1409 | OK. |
| E9 | 6971-7137, Prop. ex:inverse, (ex:norm) 6979, (ex:energy) 7051, (ex:finalbound) 7093 | (ex:linear) with the prescribed left values has exactly one solution with finite weighted norm; the norm tends to 0 with n_0; all conditions of (iii) of the trial set hold | Prop. no:source 6010, E4, E5, E8 | OK, Section 2.6. |

### Section 12 (l.7139-7715)

| no. | lines | claim (short) | uses | verdict |
|---|---|---|---|---|
| E10 | 7140-7185 | the trial set is convex and compact for local uniform convergence of all coordinates and convergence of the controls | definition 4977-5077 | OK. Countably many coordinates, each bounded and locally equi-Lipschitz; the norm bounds are lower semicontinuous (derivatives by duality); the independent variables satisfy no nonlinear constraint (b^inf is computed from them). |
| E11 | 7187-7192 | the map (response and controls from (no:input) 5910, c from (no:cout) 5380, v from E9) is a self-map | Props. no:cforce 5370, no:response 5916, ex:inverse | OK. |
| E12 | 7194-7265 | the map is continuous | Prop. tu:fit 3494 (continuity in every A^p), (we:Hdot), (we:c), (we:v), (tu:tw), Prop. mo:inverse 1470 with its normalisations | OK, Section 2.7. |
| E13 | 7267-7304 | Schauder-Tychonoff fixed point theorem (proof through Sperner's lemma) | E10-E12 | OK (standard; the proof given is correct). |
| E14 | 7306-7343, (so:change) 7318 | a fixed point satisfies X'=F(t,X), and u=e^{-2iM_0t}(Psi+Id)T(UX) solves (in:nls) on [0,infinity) | (no:deriv) 5958, (we:phi0) 5081, Prop. ca:nf | OK. On the nonclass axis c'+v' gives Pi_aF(t,X); X is continuous across entries because the left trace of v is the selected value; Omega^inf_x-phi_x'=x^2+chi_x(I(X)) restores the full axial shift. |
| E15 | 7333-7343, 7345-7386 | smooth on [0,infinity); global smooth solution for all real t | (we:moment), growth of D faster than every power, conservation laws | OK. At t=0 only the finitely many classes with n/C_*<=n_0 have entered; all others are in v(0) and pay D(0,k). |
| E16 | 7388-7487, (so:strong) 7398, (so:tame) 7433 | kinetic energy >=eps^2 in S_n for T_n<=t<T_{n+1}, n large | (mo:units) 1206, (mo:row), (we:respond), Prop. ca:nf | OK. 104=8*13; the square root of the sum is >=sqrt(26)eps-o(eps)>4eps; tame estimate for (Psi+Id)T-Id. |
| E17 | 7489-7590, (de:formula) 7508, (de:chart) 7519 | e^{2iM_0t}u=Psi(Z(t))+C(t)+o_{H^1}(1), \|\|C\|\|\_A<=C'sqrt(n)/R_n, \|\|C\|\|^2_{H^1 dot}->K=104eps^2 prod_{j>=n_0}(1-5j^{-20}) | (ca:star), (ax:vac), dominated summation of (we:respond) | OK, Section 2.8. |
| E18 | 7592-7631, (de:energy) 7627 | u_ax=e^{-2iM_0t}Psi(Z(t)) solves (in:nls), is almost periodic in A^1, M(u_ax)=M(u), E(u)=E(u_ax)+K; u-u_ax->0 in H^s, 0<=s<1 | (tu:axial) 3047, (tu:tw) | OK. |
| E19 | 7632-7654, (de:escape) 7637 | both limits in (in:defect) equal K; (in:ann) | E17, E18 | OK. |
| E20 | 7656-7684, (de:growth) 7657 | for every fixed s>1: \|\|u(t)\|\|\_{H^s} ~\_s R_n^{s-1} on [T_n,T_{n+1}); logarithmic limit s-1; o(t^{s-1}) | E19, (we:moment), (we:Dtail) 4840 | OK, Section 2.9. |
| E21 | 7686-7714 | K/E(u)>gamma and \|\|u(0)\|\|_{H^1}<eta | eps_0=eps, eps_*=eps^2, then n_0 | OK. E(u_ax)<=C eps^4+o(1), K>=26eps^2, M_0=eps^2+o(1). |
| E22 | Theorem th:target (i)-(iii), 146-192 | main theorem | E14-E21 | OK. (i): E17, E19, E21. (ii): E18. (iii): E20. T_{n+1}/T_n->sqrt2, T_n/R_n=e^{n/F(n)}->infinity, log T_n/log R_n->1. |

## 2. The delicate steps, written out

### 2.1 The weight Z (E4)
A positive block parameter D_0 is 5\*4^m, from rows of steps 2m-1 and 2m, or 24\*4^m, from rows of steps 2m and 2m+1 (from the colours: step n even gives 5\*2^n and 24\*2^n,
step n odd gives 24\*2^{n-1} and 5\*2^{n+1}). So at most two consecutive steps feed one block. The integral of d_{D_0} is <=C_2 jF(j) by (mo:gain).
- Bound: Z>1 forces b(t)>=j-O(1), so theta<=8C_2 jF(j)<=(8C_2/C_E+o(1))E<=E/10.
- Return to 1: theta(t^+)<=8C_2 jF(j), and theta falls at the rate E_1'/8, so E_1 must grow by 64C_2 jF(j). By T_{2j} it grows by C_E(2jF(2j)-jF(j))-O(C_E F(j))=C_E jF(j)(1+o(1)); the text uses the lower bound C_E jF(j)/2. Both are enough. So Z=1 after T_{2j}; hence n/2-O(1)<=j<=n+O(1) where Z>1.
- Rate: while theta rises, d_t log(ZM)>=mu-o(1)E_1'+8d; while it falls, >=mu-(1/8+o(1))E_1'. In both cases >=mu/2+8d (in fact (7/8-o(1))mu+8d).

### 2.2 The purely axial part of B (E5d)
Both ends are transverse, r_1=(x_1,y), r_2=(x_2,-y), common grade l>=n_0, and mu>=c/T_l at both. Letters c_x cost R^{-1.45}=o(1/T). Degrees >l^2 and the remainder cost e^{-cl^{3/2}}.
Otherwise \|r_1\|^2+\|r_2\|^2 (at least 2*2^l) is balanced up to e^{sqrt l} by at most l^2 axial squares of the other sign, so one axial letter has size >=cR_l/l.
The probe is smaller (R_{n_0}^{1/10}); cores and tuning letters of this size cost exp(-lF(l)^{1.5}); so it is a horizontal class of index j>=l-O(log l), amplitude <=CA_j.
- If l<j-199j/F(j): log(R_j/R_l)>(199/2)(log 2)j/F(j)=68.97j/F(j)>60l/F(l), so j^CR_j^{-1} is o(1/T_l) even after summing over j.
- Otherwise omit costs >1.06j/F(j): sum_j j^CA_je^{-1.06j/F(j)}=o(1/T_l), since A_j=R_j^{-1+o(1)} and T_l^{-1}=R_l^{-1}e^{-l/F(l)}.
- What remains satisfies the hypotheses of Prop. ar:testsprop(iii) with parameter j: h the horizontal class, heights divisible by 2^{floor(j/2-100j/F(j))}, integer errors e^{sqrt l}<=exp(j/F^{1000}).
 Conclusion: either g=p^2 and the heights are 0,0 (impossible here), or the two ends are the donors of h. These have equal absolute heights, so exchanging the heights is a reflection, and they are *selected* sites, projected away.
- Timing: H_j enters at a(j-1), its donors of step j only at a(j). In between the reference of H_j is 0 and its response carries e^{-min(L_j,1.4E)}=e^{-1.4E}, because L_{j-1}>=100E(1-o(1)) (C_*>100C_E). Summable, o(1/T). Donors of the other row with head H_j (step j-1) and of P_j, Q_j enter together with the head.
- The bound relative to 1/T_l may be taken in the supremum over l, since B maps the coordinates of height y to those of height -y.

### 2.3 One nominal transverse letter (E5e, E5f)
Two transverse letters give R^{-2+o(1)}. One letter outside the active step: E2. One letter h of the active step n: the signed heights of the two ends add up to +-Y_h, grade n+O(1).
- If min(l_1,l_2)<n-199n/F(n), both grades agree and n^CR^{-1}=o(1/T_{l_1}).
- Otherwise the remainder and degrees >n^2 are o(1/T), and costs >1.06n/F(n) give n^CR^{-1}e^{-1.06n/F(n)}=o(1/T). In the retained list all axial positions are R^{o(1)}.
 A conjugated letter h would give three energies of the same sign, one of them ~R^2: impossible.
- An unconjugated h: Prop. ar:testsprop(iii) with parameter n. Case g=p^2: the first coordinates are xi_h, p with heights (Y_h,0) or (0,Y_h). The first contains the selected site h (projected away); the second is a glancing pair (B_g).
 Case of a row: the ends are the donors of h, possibly with exchanged heights. Unexchanged donors are selected; exchanged ones have unequal absolute heights and lie in the block of D_0=\|Y_a^2-Y_b^2\| (B_d).
- Size on exchange pairs: Prop. co:row holds for the exchanged heights, \|x_h\|<=\|x_h^0\|+r_n^{tr}, f_e=2T_nA_nk_e/sqrt(...), so the entry is <=(C/T_n)\|f_e^0x_h^0\|+o(1/T_n). An M class is a donor in at most 4 rows (R rows), an A or B class in one such row; so the row and column sums are <=d with a fixed C_1.

### 2.4 The function G (E7)
Phi=e^{ikx-ik^2t}, F_k=Phi(1+f+g). On a pair (q,p): k^2+q^2-p^2-(k+q-p)^2=-2(k-p)(q-p), so the free part of f cancels -V Phi, except for q arbitrary, p=k, which gives -2e^{-ik^2t}conj(W_k)W.
The cubic terms cancel to leading order because N_W conj W-W conj N_W=0. g=(U^2-<U^2>)/(8k^2), U=D^{-1}V, cancels -Vf at order 1/k. All remaining terms are n^C/K^2+n^CR^{-.65}/K.
With a=e^{ik^2t}z_k, G=-F_k/(2 conj a): coefficient of W is conj(W_k)/conj(z_k)=1+O(n^CK^{-1/2}); derivative of 1/conj a: n^C(K^{-1}+KR^{-.7}); other errors n^C(K^{-1}+R^{-.65}). K is in [R^{.008},R^{.11}], so the total is <=n^CR^{-.004}<=R^{-.002}.
The point of the construction: the source W itself is *not* removed by a spectral gap (there is none), but by the identity above. No lower bound on differences of the frequencies of the limiting axial solution is used.

### 2.5 The matrix K (E8)
Sizes: \|\|J_h\|\|<=R^{-1+o(1)}R^{.12}<=R^{-.87}; \|\|dS[u]g\|\|<=CA_n; so \|\|K'_h\|\|<=CR^{-.87}. Lower component: omega=-(2P_0 conj W+(P_0 conj W)^2P_0 psi)/(2y^2), \|\|omega\|\|<=CR^{-1.88}; d_t omega, D^2 omega <=CR^{-1.1}; \|\|2y^2 omega+2conj W+conj W^2 psi\|\|<=R^{-.09}.
Error sources of (ex:Kprime) and (ex:Kres): alpha times R^{-.002}; R^{-1.15}, R^{-1.5}, R^{-.7-.87}; anomalous matrix R^{-.9-.87}; truncation at R^{1/2}: R^{-.49-.87}; (A-A_0)K: R^{-1-.85+o(1)}. The largest is R^{-1-.002+o(1)}<=R^{-1-.0015}, after adding the n^C columns <=R^{-1-.0005}.
Weights: *M* is the same number at all ends of K, K', B_g, so conjugation changes only the two terms with A_0, and *M*A_0*M*^{-1}-A_0=o(1/T) is multiplied by \|\|K\|\|<=R^{-.85}.
With v=u+K conj u one gets i u'=Au+(...)conj u with coefficient -(iK'-AK-K conj A-B_g): signs checked.

### 2.6 The energy estimate (E9)
(1+KK)EE=B_s-RR+(B_s+B_g)KK+[B_d,KK] in the doubled space (KK, EE, RR = the doubled matrices), checked exactly. [B_d,KK]=0: the supports are disjoint. B_gKK=O(R^{-1.85+o(1)}).
With U=*M*u: d/dt\|\|U\|\|^2>=2<(mu/2+8d)U,U>-2<dU,U>-o(1)<mu U,U>-2\|<*M*f',U>\|>=c\|\|sqrt(mu)U\|\|^2-C\|\|mu^{-1/2}*M*f_v\|\|^2. The Hermitian part contributes nothing except through its commutator with the weight.
Jumps: factors 1+CR_n^{-.85}, product finite; entry data \|\|*M*y_ent\|\|<=n^CA_je^{E+1-1.4E}, summable (D=W=1 and Z=1 at an entering class).
Zero data at a finite time, estimate uniform in that time, Cauchy as the time tends to infinity. Uniqueness: int mu\|\|U\|\|^2<infinity and int E_1'=infinity give times with \|\|U\|\|->0; the homogeneous estimate with these final values gives U=0.
Since Z>=1 this is (we:v) with a bound o(1). \|v_k'\|<=1 from bounded row sums; evenness in y by uniqueness.

### 2.7 Continuity of the map (E12)
On a compact time interval only finitely many classes have entered; the tails of c and v in every fixed moment are uniformly small, because D grows faster than every power. H^inf converges by the uniform tail (we:Hdot): sum_m T_mR_m^{-2.5}. Hence b^inf converges (Prop. tu:fit), then the shifts, the phases phi, all coefficients.
Images have convergent subsequences (compactness). A limit solves the limiting equations with the same normalisations, and is therefore the image of the limit, by uniqueness: (a) selected part: with zero forcing the two departures give 0; M and R vanish after the plateau; the plateau displacement of the diagonals must vanish;
 on a private cycle of odd length m this is a square system for the m complex controls (sum of neighbours, no zero eigenvalue for odd m) coupled to the horizontal traces with a factor of norm <1/2, so all controls vanish; (b) exterior part: Prop. ex:inverse, whose norm passes to the limit because Z depends only on the reference path.
The normalisations are not in the statement of Prop. mo:inverse but in its proof; the text says so and lists them (l.7224-7237). Part A re-derived this uniqueness as well.

### 2.8 The formula for u (E17)
UX=(Z,0)+C+o(1) in H^1 and A: private residues of old steps <=C'eps delta_j, responses <=C'eps e^{-(j-1)^{.2}} per step, dominated summation. Then (Psi+Id)T(UX)-Psi(Z)-C: linear part (dV-Id)C has columns O(R_n^{-1/2}) at the support of C; output frequencies <=2C_1R_n cost R_n*R_n^{-1/2}\|\|C\|\|\_A->0; larger outputs take the derivative from the background, \|\|Z\|\|\_{A^1}\|\|C\|\|\_A->0; terms with two factors C: \|\|C\|\|\_A(\|\|C\|\|\_{H^1}+...)->0.

### 2.9 The growth of all Sobolev norms (E20)
Lower bound: (in:ann) and s>1. Upper bound in H^s: classes of steps j<=n: sum_jC_sR_j^{s-1}<=C'\_sR_n^{s-1}; classes of steps n<j<=C_\*b(t) that have entered but not started: R_j^{s-1}e^{-nF(n)}n^C<=e^{O_s(C_\*n)-nF(n)}->0, because F(n)->infinity;
b^inf: fixed list with all moments; c: (we:moment); v: \|\|D^{-1}\<k>^s\|\|e^{-E}<=e^{O_s(C_\*n)-C_EnF(n)}->0. The nonlinear maps preserve the bound (moment on one letter). So \|\|u(t)\|\|\_{H^s}~\_sR_n^{s-1} for T_n<=t<T_{n+1}, for every s>1 with constants depending on s and on the solution.
log t/log R_n->1 gives the logarithmic limit; R_n/t<=e^{-n/F(n)}->0 gives o(t^{s-1}). This agrees with the general upper bound O((1+\|t\|)^{s-1}) of part G. The bound of Bourgain's conjecture (t^{delta} for every delta) is violated for every s>1 at all late times.

## 3. Interface list

### (i) Taken from other parts, in the exact form used

*From part A (l.94-1764).*
(A1) Blocks (l.1134-1175): for D_0=\|Y_a^2-Y_b^2\|>0 at step j the set of sites (xi_v,y) with \|y^2-Y_v^2\|=D_0 is finite, of size O(j); its classes have index j+O(1), its heights v_2(y)=j/2+O(1); no site has y=0.
(A2) Donor pairs of rows with a horizontal head have opposite heights, hence equal absolute heights (rows (i) and (v), l.687-691, 713-719, and the B rows into H_{n+1}).
(A3) (mo:gain) l.1367 with a constant independent of C_E. The path is fixed before the weights, so there is no circle.
(A4) Weights (mo:wait) 1423, (mo:tail) 1435, entry times 1400-1409. (A5) (mo:derivativeE) 1397.
(A6) Prop. mo:inverse 1470 with the normalisations of its proof (zero at T_j, l.1494-1497; J-projections on the two departures, 1572-1593; stable private part zero at the end of the plateau, 1614-1617) and the affine graph with linear part <=n^{-900} (l.1677).
(A7) Terminal private amplitudes are a fixed multiple of delta_jA_j (l.1316-1319).

*From part B (l.1765-3712).*
(B1) Test (ii) with a replaced height (l.2543-2567), for all marks in blocks generated at steps between n/3 and 2n, used at parameter m=max(n_0,floor(n/20)).
(B2) Test (iii) (l.2568-2589) for every class h of index m+O(1), **including horizontal h** (Y_h=0), budget 1.06m/F(m), integer errors up to exp(m/F^{1000}); with m=n for one active transverse letter and with m=j for a marked horizontal class of index j.
Re-derived here: the identity (ar:V) l.2753, the forms Q for a row containing h, the table of nonsquares A(A+4B), B(B+4A). See also Section 7, items 7 and 8.
(B3) (tu:tw) 3069 and \|chi_x\|<=C/\<x>^2 (3080-3084). (B4) Prop. tu:fit 3494 with continuity of b^inf in every fixed A^p. (B5) Probe: k_\*~R_{n_0}^{1/10}, terminal amplitude eps_\*/\|k_\*\| (1898-1901).

*From part C (l.3713-4797, 8807-8980).*
(C1) Prop. ca:nf 3845: \|Delta\|<=exp(sqrt m) on P, remainder e^{-cm^{3/2}}, axis fixed, starred norms. (C2) Consequence l.4067-4078 with theta=.98: decay \<x>^{-.98} of S-Id, S^{-1}-Id and of the nonlinear part of H^c; first two axial derivatives of S, S^{-1} bounded on A.
(C3) Prop. co:row 4140 **also for exchanged donor heights**, and (co:time) 4760. (C4) (co:bounds) 4102 and the rule "omitting cost >M costs e^{-M}" (4115-4119).

*From part D (l.4798-6105).*
(D1) Lemmas we:product 4834, we:basic 5100 ff., (we:moment) 4963. (D2) Rules 1-3 of l.5297-5330, (no:discard) 5244. (D3) Props. no:cforce 5370, no:response 5916, (no:deriv) 5958.
(D4) Prop. no:source 6010: \|\|mu^{-1/2}ZMf_v\|\|_{L^2}=o(1) and summable entry data, for **every** Z with 1<=Z<=e^{E/10} that is 1 outside the blocks with n/3<=j<=2n (hypothesis stated at 6003-6009).

*From part F (l.7716-8806).* (F1) Prop. ax:chart with (ax:moment) 7769. (F2) (ax:vac) 8544: f_n=1-D^{-1}V/(2n)+O((K_o/\|n\|)^2), h_n=O((K_o/\|n\|)^2), used at 6582-6592 (K_o=2+K^{1/2}, \|n\|~K), 6826-6839 (K_o=2+R^{.2}) and 7558-7565 (K_o=2+R_n^{1/2}).

### (ii) Supplied by part E, in the form verified

(S1) To D: the concrete Z of (ex:danger) satisfies exactly the hypothesis of (D4).
(S2) To A and D: C_E>1000(C_2+1), then C_\*>100C_E (so also C_\*>5); quoted correctly at l.1378-1381.
(S3) Prop. ex:inverse gives (we:v) with norm o(1), \|v'\|<=1 and evenness, i.e. part (iii) of the trial set.
(S4) Theorem th:target (i)-(iii) in the form of l.146-192. (de:formula) is slightly stronger than the remark at l.199-202.
No other section quotes a statement of Sections 11-12 in a stronger form than proved.

### (iii) Comparison with the reports of the other parts

Read on 29 December 2026 between 17:00 and 17:26 UTC: part-A.md, part-B.md, part-C.md, part-D.md, part-F.md and part-G.md. All six have the verdict "CHECKED, NO GAP". No disagreement was found.

| Item | Their report | Agreement |
|---|---|---|
| A1-A7 | part A, Section 2(ii): blocks (at most two consecutive steps), equal heights at horizontal heads, (3.4) with the constant 200+o(1) independent of C_E, weights, energies, terminal private values, uniqueness with the normalisations of l.7228-7236 | yes. Part A also notes that part E needs B_0 slightly larger than l.1394-1395 says. |
| B1, B2 | part B, Section 3(ii): test (iii) "6389-6410 (parameter j, errors e^{sqrt l}, horizontal mark) and 6440-6460 (heights in either order)" | yes, with horizontal h and with the interchanged heights |
| B3-B5 | part B: the fit has radii S_N(1+O(Q_N^{-1})) and is continuous in the product topology | yes |
| C1-C4 | part C, Section 5(ii): Prop. 7.1, the consequence with theta=.98, Prop. 8.1 for interchanged heights, the same carrier phase, cost rule | yes; part C lists my uses at 5979-5987, 6350-6357, 6429-6442, 6464-6474, 6731-6757, 6915-6933, 7452-7465, 7547-7562 |
| D1-D4, S1, S2 | part D, Section 5(ii): (we:Dprod) also with input and output exchanged (6307), (we:moment) with the probe treated separately (6513), Lemma we:basic, rule 3 and (no:discard) for rows and columns with one block mark (6316-6334), Props. no:cforce, no:response; Prop. no:source "for every Z with 1 <= Z <= e^{E/10}, Z=1 off the blocks with n/3 <= j <= 2n; (ex:Zprop) 6233 supplies exactly these two properties" | yes, in both directions |
| F1, F2 | part F, Section 4(ii): (ax:moment) with p=0,1,2 at 6520-6536, 7213-7220, 7592-7602, 7676-7683; vacant column at 6581-6593, 6826-6832, 7555-7565, in each case \|n\|>=4K_o | yes |
| G | part G: \|\|u(t)\|\|_{H^s}<=C(1+\|t\|)^{s-1} for all smooth solutions | not used here; consistent with E20 |

## 4. Parameters: inequalities used and order of choice

Order: geometry (incidence bounds) -> C_1 (l.6251) -> C_2 (from (mo:gain) and C_1) -> B_0 -> C_E>1000(C_2+1) -> C_\*>100C_E -> eps, eps_0=eps, eps_\*=eps^2 small (small amplitudes are fixed before the thresholds, l.1811-1812) -> graphs, B_N, C_N, F, U -> n_0 last (l.1853).
No parameter is chosen in terms of a later one. C_2 does not depend on C_E, because the path and (mo:gain) do not.

| inequality | where |
|---|---|
| C_E>80C_2 and C_E>128C_2, up to factors 1+o(1) (text: C_E>1000(C_2+1)) | (ex:Zprop) |
| C_\*>100C_E (used: L_{j-1}>=1.4E for j>C_\*b), C_\*>5 | 6400-6408, E5b |
| B_0 so large that W_l=1 for all l>=n-O(1) and t<=T_{n+1} (a little more than l.1394-1395 asks) | 6292-6296 |
| (199/2)log 2=68.97>60; 1.06>1; F(j)->infinity | 6376-6392 |
| exp(sqrt l)<=exp(j/F(j)^{1000}) for l<=j+O(log j) | 6393 |
| 1/110>.008; 1/10<.11; -.008/2=-.004<-.002; .11+o(1)<.12; .22+o(1)<.24 | Lemma ex:primitive |
| .24-.35=-.11<-.09; .7+.12=.82; .12-2=-1.88; .82-2=-1.18<-1.1; -1-.002<-1-.0015; -.18-1<-1.15; -.7-.87<-1.0014; -.49-.87<-1.3 | Prop. ex:glance |
| .0005(log 2)/2>1/F(n), that is F(n_0)>5771 | (ex:Kres) against mu>=c/T=cR^{-1}e^{-n/F(n)} |
| 8*13=104, 104/4=26, sqrt 26>5, prod tau_j>=1/2 | E16, E21 |

The condition F(n_0)>5771 is covered by l.1853 ("The lower bounds on F(n_0) are imposed last by choosing n_0"). It shows that the theorem is purely qualitative: with F=O(log log x) (l.1840) n_0 is at least doubly exponential in this number. Parts A and D find conditions of the same kind (log n_0 larger than about 10^6F(n_0); log n_0>10^{67}).

## 5. Remarks (no effect on the statements)

1. L.6200-6208: the sum over j in J_{D_0} runs over steps j>=n_0.
2. L.4860-4861 (used at 6306): D>1 begins at \<k>~R^{4C_\*}, not R^{2C_\*}/2. The quoted inequality is weaker and true.
3. L.6952-6960: the sentence on conjugating with *M* is brief; the complete argument is in 2.5.
4. L.6344-6410: two large horizontal letters (rectangles with two horizontal corners) are not mentioned. They are covered: the second letter belongs to the list (p,g) of test (iii) if its cost is <=1.06j/F(j), and otherwise it is omitted; see 6.1.
5. L.7012-7016: f' is (1+KK)^{-1} applied to i(f_v,conj f_v); the text explains the factor i only at l.7035-7039.
6. L.6439-6442: "incompatible with the kinetic cutoff" uses that the axial positions in the retained list are R^{o(1)}, stated just before.
7. L.7224-7237: the uniqueness used here is a property of the solution constructed in the proof of Prop. mo:inverse, not of its statement. The text says this. It would be better to put the normalisations into the proposition.
8. L.6294-6296: the choice of B_0 has to be read as "for the whole cell t<=T_{n+1} and all grades >=n-O(1)".
9. The letter Z is used for the block weight (Section 11) and for the limiting axial list (l.7499); C(t) is used for the moving part. The text says so for Z.

## 6. Attempts to break the argument

1. **Rectangles with two horizontal corners** (x_1,0),(x_2,0) -> (p,y),(q,-y). Two large letters give A_jA_{j'}=R^{-2+o(1)}=o(1/T). The dangerous case is x_2=0 (fixed amplitude, about eps_0), or a small core or tuning site (amplitude R^{-o(1)}): the coupling would be about eps_0/R or R^{-1-o(1)}, not small against 1/T.
 Direct argument for exact resonances: x_1=X+d, X=c2^{n/2}, y divisible by T_*=2^{floor(n/2-100n/F)}, d and x_2 of size 2^{o(n)}, d not equal to x_2. The two conservation laws give (p-x_2)(q-x_2)=y^2 and (p-x_2)+(q-x_2)=X+(d-x_2). The sum has 2-adic valuation v_2(d-x_2)=o(n), so one factor has valuation at most o(n); the other then has valuation >=n-o(n), but it is O(2^{n/2}), so it is 0 and y=0.
 So this family contains no exact resonance off the axis as soon as d is not x_2 (for d=x_2 there are solutions, for example p-x_2=q-x_2=+-y=X/2). In test (iii) this is the condition d_h not equal to p, with (p,g)=(x_2,x_2^2), that is the case g=p^2. Near resonances, with an energy difference 0<\|Delta\|<=e^{sqrt l}, need the probabilistic part of test (iii) (Lemma ar:det(i): then g differs from p^2 and the discriminant -8(g-p^2) is not 0). OK.
2. **Low grades** (l<n-199n/F). Resonances with rate n^C/R are not excluded there, and unstable directions may exist, but their rate is much smaller than 1/T_l, which the weight W_l pays. All finite grades are >=n_0 because the heights lie in 2^{n_0/2}Z, so e^{-cl^{3/2}} and l^2 are meaningful for every l. OK.
3. **The Hermitian part A.** Its off-diagonal entries of size n^C/R are not small against mu. They are harmless: A enters only through commutators with the weights and in [AA,KK]. OK.
4. **Horizontal heads P_j, Q_j stay nonzero for ever, with periodic coefficients.** Their donors are selected classes, treated by the finite system (odd cycles, no zero eigenvalue); in the exterior they could act only on exchanged heights, which are the reflected donors. OK.
5. **The shared head H_j between a(j-1) and a(j).** The donors are still exterior while the head is selected. Factor e^{-1.4E}, see 2.2. OK.
6. **Exchange pairs of transverse heads during the repetitions** (s>8). The reference of all transverse heads vanishes after t_j^+; the responses carry e^{-E}. So B_d=0 there and the rest is o(1/T). OK.
7. **One block fed by infinitely many steps**, so that Z would not return to 1. Only two consecutive steps, 2.1. OK.
8. **Block sites that are classes or axis sites.** Excluded: first coordinates are distinct, D_0>0, D_0 not a square. So B_d and B_g have disjoint supports. OK.
9. **Couplings of (xi_h,0) to (p,y) with \|p\|>R^{1/2}.** They come only from omitted terms, <=n^CR^{-1}e^{-1.06n/F}=o(1/T), and are part of B_s. OK.
10. **The initial interval t<T_{n_0}**, where E is constant. mu=1/T_{n_0} through E_1; no active step; B_g=B_d=0. OK.
11. **Entries.** X is continuous, v loses coordinates, KK jumps O(C_*+1) times per cell; the sum of R_n^{-.85} over the cells converges. OK.
12. **Frozen phases.** They are exact only at the fixed point. For a general trial the equation of E9 is still linear with a real quadratic Hamiltonian; at the fixed point the frozen phases equal the true ones. The site x=xi_h carries c_x and v_x; both use the same rotation. OK.
13. **Circular constants.** See Section 4. The o(1) in (ex:small) depend on C_E, C_*, eps, which are fixed before n_0. OK.
14. **Is K exact or only approximate?** Exact: the errors of the cut operations are superpolynomially small and tend to 0 along the cells, and the private residues belong to the limiting axial list Z. For fixed n_0 the reference kinetic sum converges to 104eps^2 prod(1-5j^{-20}) by exact conservation in each operation; the responses give o(1) as n->infinity. OK.
15. **Later classes in high Sobolev norms.** 2.9; this is where F->infinity is needed. A bounded F would allow the statement only for s below some bound. OK.
16. **Terms with v that are not small in *M*.** v is bounded in the norm with M, not with ZM; terms at least quadratic in v gain e^{-E}, more than Z<=e^{E/10}. The linear terms are in the operator. OK (part D, Prop. no:source).
17. **A growing solution of the homogeneous equation in the class (ex:norm).** Excluded by the last step of 2.6. OK.
18. **Continuity at a trial where an entering class has a different left and right trace.** The two traces are independent coordinates of the trial; the map prescribes the new left trace as the old right trace. At a fixed point they agree. OK.

I found no way to break Sections 11 and 12.

## 7. Computations (exact unless marked "numerical"; they support the hand check and prove nothing for general n)

1. `glancing_identity.py/.out`: (ex:F) for random trigonometric polynomials W, with W_t defined by the equation, in exact rationals. K^2\|\|LF_k+2e^{-ik^2t}conj(W_k)W\|\| for K=20, 80, 320, 1280: 7.58, 7.11, 7.030, 7.011 (seed 1), 7.01, 6.47, 6.382, 6.362 (seed 2), 8.92, 8.33, 8.221, 8.196 (seed 3): stable to about 0.3 percent between K=320 and K=1280. K^2\|\|f+D^{-1}V/(2k)\|\| and \|\|Df\|\| are bounded.
2. `glancing_source.py/.out`: the pair (psi,omega) in the full 2x2 physical operator, K=20, 80, 320 and y=K^{10}: upper residual O(1/K), lower residual O(K^3/y^2).
3. `algebra_checks.py/.out`: the identity for (1+KK)EE, the entries of RR, K_1conj(A_0)=0, the transposition, Re<-iAU,U>=0.
4. `conj_derivative.py/.out`: (ex:intertwine) and (ex:column) with all error terms, for polynomial S, H^c, Z_0.
5. `exponents.py/.out`: all exponents of Section 11 and the threshold F>5770.78.
6. `glancing_sim.c/.out` (**numerical**, illustration): the glancing system with coupling alpha=.004 up to alpha\|\|W\|\|t=12.6 stays within 1 percent of its initial size when W solves the axial equation, and grows by the factor 2*10^5 when the nonlinearity in the equation of W is switched off. So the cancellation of 2.4 is real and necessary.
7. `square_search.py/.out`: algebraic core of Prop. ar:testsprop(iii). By (ar:V) a solution of the pair equation that exists for all offsets needs the quadratic form Q=(d_h-p)^2+2(g-p^2) of the free offset parameters to be a constant C times a square t_0^2, C a rational square, and d_h-p proportional to t_0.
 All connected forests of rows in the universal cover of the incidence graph (families H, A, M, R, B, P, Q, all colours and signs, both parities), all classes h in them, all multipliers m_f, (p,g)=sum m_f(p_f,g_f), in exact integers: 1 row, \|m\|<=300; 2 rows, \|m\|<=40; 3 rows, \|m\|<=5; 4 rows, \|m\|<=2; together 30,803,544 cases.
 Rank <=1 occurs only for: (a) h the head and m=+1: C a square, cross term proportional: **the listed donors**; (b) h a donor and m=+1: C=5, 7, 21, 33, -5, -15, -19 up to squares, never a square (this is the table A(A+4B), B(B+4A) of the paper); (c) h a horizontal head and m=-1: C=-1; (d) pairs of rows at a common class with multipliers (3,-2): C=1 but cross term not proportional; (6,-5), (11,-10), (21,-20): C=-15, -55, -35.
 So there is no unlisted identity in this range. Two complements that hold without restriction on the number of rows and on the multipliers (short proofs, by the last-row argument of Lemma ge:rigidity):
 - *A second component does not help.* If q has rank <=1 and some multiplier on a component without h is not 0, then on that component either (p_2,g_2) vanishes identically, which is excluded by the independence of squares, or 2g_2=(const)p_2^2. Translation of all offsets shows that the constant is 2/S, S=sum of the multipliers, so g_2/S=(p_2/S)^2; the last-row argument leaves only one row with g_e=p_e^2, but g_e-p_e^2=2rho z^2 is not 0.
 - *Rank 0 never occurs.* The last-row argument leaves only one row through h, with multiplier 1, and 2(1+s^2)=(1+s)^2 or 2(1-s^2)=(1-s)^2, that is s=1 or donors in the ratio -4 to 1; neither occurs.
 The paper needs less, because the budget 1.06n/F allows at most one whole core occurrence at steps >=.8n (l.2905-2911).
8. `resonance_enum.c`, `run_enum.sh`, `resonance_enum.out` (exact integer arithmetic, random samples; **an illustration of Prop. ar:testsprop(iii), not a proof**): all solutions of r_1+r_2=(xi_h+p,Y_h), \|r_1\|^2+\|r_2\|^2=xi_h^2+Y_h^2+g for one row of the real geometry (A+A->H, A+A->M, M+M->R), n=80 and 100, heights divisible by 2^{n/2-s}, s=6, 9, 12, 14, random offsets of size <=V, V=8,...,131072, \|p\|<=4 or row moments.
 The listed solutions were found in every sample. *Structured moments* ((p,g) of the row with h the head or a donor, minus the row moments, g=p^2): 1,770,546 samples, **no** unlisted solution. *Random moments* (small generic (p,g), or the row moments plus a small error): 484 unlisted solutions in 855,848 samples; the frequency falls with the size of the offsets, from 0.5 percent (V=8) to 0 in 193,599 samples (V>=8192).
 So unlisted near-resonances exist for some offsets; they are accidents, and the proposition avoids them by the choice of the offsets. For n=60, s=12 the divisibility is too weak for the factorisation argument (T_*^2=2^{36} against 16R=2^{34}) and 298 unlisted solutions appear for structured moments: the hypothesis on the heights is needed.

## 8. Coverage

Lines 6106-7715 are covered completely; nothing is left open in this part. Not checked by me: the proofs of the statements in Section 3(i), except where Section 3 says "re-derived".
What is shown: if the statements of Section 3(i) hold in the quoted form, then every statement of l.6106-7715 holds, and with it Theorem 1, for n_0 large. The computations of Section 7 are support, not part of the proof.
Finished 29 December 2026, 17:27 UTC.
