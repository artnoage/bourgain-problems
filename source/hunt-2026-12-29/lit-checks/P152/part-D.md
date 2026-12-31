# Part D audit (P152): Sections 9 and 10 of X. Chen, hexagon:2612.07792v1

Auditor D, 29 December 2026 (started 16:11 UTC). TeX lines 4798-6105 of `refs/P152/NLS-Escape-Xi-Chen.tex`
("l." = TeX line of that file). Scripts and outputs: `part-D-scripts/`.
I read the whole paper once and my lines four times. Every definition, estimate and proof step of l.4798-6105 was redone by hand.
The exponents, the combinatorial rules and the low-degree resonances were also tested by computer (Section 9); these tests support the
hand check, they do not replace it. This is an audit by an AI system; no human has checked it.

## 0. Verdict

**CHECKED, NO GAP** in l.4798-6105, *conditional on the statements that this part takes from other parts* (Section 5(i)). No error found.
There are seven small remarks on wording and on cases that the text leaves to the reader (Section 8); I carried these cases out,
and no statement changes.

The three questions of the assignment:

| Question | Answer |
|---|---|
| (a) Is every term of the transformed interaction accounted for? | Yes. Section 2 lists all outputs (selected transverse, selected horizontal, nonclass axial, unentered classes, other transverse sites) against the number of exterior inputs v (0, 1, at least 2) and says where each term is treated. No case is missing and none is treated twice. |
| (b) Do integrations by parts use phases bounded below? | Part D contains **no** integration by parts in time. All its bounds are bounds of absolute values. The divisions by phases on which it relies are in Prop. ca:nf (only terms with \|Delta\| > exp(sqrt m) >= exp(sqrt n_0) are divided) and in Appendix B (divisors >= L\|n-m\| >= L and >= L^2). Terms with small \|Delta\| are kept, and the integer tests show that they are prescribed rows, ordinary diagonals, or small. See Section 3. |
| (c) Do the errors sum over all n and over t >= 0? | Yes. Section 4 lists every sum. All tails start at n >= max(n_0, j/C_* - 1) and are geometric in n; the constants do not depend on n. |

Notation. R=R_n=2^{n/2}, g_n=e^{-n/F(n)}, T_n=R_n/g_n, L_n=nF(n), A_n ~ eps/(R_n sqrt(h_n)), n/2 < h_n <= n; b=b(t) with T_b=t (b=n_0 for t<T_{n_0}),
n=floor(b) ("cell n"); E=C_E b F(b), E_1=E+min(t/T_{n_0},1); grade l(k)=2v_2(k_y) (infinity on the axis); W_l=exp((t/T_l-B_0)\_+);
D = frequency weight, equal to 1 for \<k> <= R^{4C_\*}; M=e^{E_1}W_lD; mu=E_1'+1_{t/T_l>B_0}/T_l; t_j^+=6T_j/5. Step j enters at a(j) (0 or T_{j/C_\*}).
Row types of a step j: T1 A+A->H_j, T2 A+A->M, T3 M+M->R, T4 B+B->R, T5 B+B->H_{j+1}, T6 A+A->P, T7 B+B->Q.
N=(b^inf+H+c, w^s) nominal list, v exterior variable, X=N+v.

## 1. Statement by statement

### Section 9 (l.4798-5191)

| no. | lines | claim (short) | uses | verdict |
|---|---|---|---|---|
| D1 | 4808-4828, (we:phi) | cells; J(k)=2log_2\<k>, phi(u)=uF^{.3}; F^{.3}<=phi'<=2F^{.3}; -o(1)E' <= d_t log D <= 0; D=1 on selected classes | uF'=o(1) (l.1836-1841), (mo:derivativeE) 1397 | OK. phi'=F^{.3}(1+.3uF'/F). -d_t log D=4C_\*phi'(4C_\*b)b' and E'=C_E(F+bF')b', ratio O(C_\*F^{.3}/(C_EF)) -> 0. Selected classes have J <= C_\*b+O(1) < 4C_\*b. |
| D2 | 4834-4900, Lemma we:product | (we:Dprod) D(sum k_i) <= R^{o(1)}C^d prod D(k_i), with D^{1/2} on all factors but a largest one; (we:Dtail) \|\|D^{-1}\<k>^p\|\|\_{l^2} <= R^{C_pC_\*}, also for D^{-1/2}; (we:shift) | D1, F(u)=o(log u), F comparable on fixed multiples | OK, all cases carried out, see 1.1. |
| D3 | 4902-4928, (we:lambda) | the axial weight Lambda_b and Lambda*\_b=min(Lambda_b, L-log D) >= 0; the cap bF^6 is reached for log\<x> >= b/F^{2000} | (sc:cost) 1913 | OK. log(U log\<x>/b) >= (F^{30}-2000)log F, and 10^{-5}(F^{30}-2000) >= F^6. On cores log D <= phi(J), and D(k_\*)=1. |
| D4 | 4929-4945, (we:lambda1) | De^{Lambda*} loses at most a factor e^{.001(b'-b)} between b and b' | D1, D3 | OK. On the varying branch the b-derivative is 10^{-5}(log(.)/log F)(1-bF'/(F log F)) + 10^{-5}(bU'/U-1)/log F >= -10^{-5}/log F. Where D>1 the cap branch is active and its derivative >= F^6 beats 4C_\*phi'(4C_\*b)=O(C_\*F^{.3}). log(De^{Lambda*})=min(log D+Lambda_b, L), and L does not depend on t. |
| D5 | 4947-4959, (we:lambda2) | log\<x> <= F^{30}max(b/U,log<x'>) implies Lambda_b(x) <= Lambda_b(x')+.001b | D3 | OK. The positive logarithm grows by at most 30 log F, so Lambda grows by at most 3\*10^{-4}b. |
| D6 | 4961-4975, (we:moment) | De^{Lambda*} >= R^{-o(1)}\<x>^p for x != k_\*, each fixed p | (sc:scales) 1793, (sc:cost) | OK in the four ranges: log\<x> <= b/F^{2000}; up to J=4C_\*b (p log\<x> <= 1.4pC_\*b <= bF^6); beyond (phi' >= p); cores (cost >= cN/F against p log P_N = O(pN/F^3)). |
| D7 | 4977-5077, (we:respond), (we:Hdot), (we:wdot), (we:c), (we:mu), (we:v) | the trial set: (i) responses and controls, (ii) axial correction c, (iii) exterior v; convex, contains the reference path; mu >~ 1/T and mu >~ 1/T_l | (mo:units) 1206, (mo:norms) 1454, Prop. tu:fit 3494, (mo:derivativeE) | OK. All conditions are bounds on norms or linear conditions, hence convexity. Terminal responses CA_je^{-(j-1)^{.2}}=o(delta_jA_j) meet the hypothesis of Prop. tu:fit. Reference path: dH/dt has A^1 norm R^{-1+o(1)}, dw/dt has A norm R^{-2+o(1)}. If t/T_l <= B_0 and t>=T_{n_0} then T <= t <= B_0T_l. For t<T_{n_0}: T_l >= T_{n_0} because all grades are >= n_0. |
| D8 | 5078-5106, (we:phi0), (we:map) | rotations with phi_x=int_t^inf(chi_x(I(X))-chi_x(I^inf)); at a fixed point the equation is dX/dt=F(t,X), h(I) is removed exactly | (co:rotate) 4750 | OK. With z=e^{-i Omega^inf t+i phi}b one gets i db/dt=(x^2+chi_x(I)-Omega^inf_x+dphi_x/dt)b+rotated dB, and the bracket is 0. |
| D9 | 5107-5191, Lemma we:basic, (we:ws) | \|\|phi\|\|\_inf <= R^{-.3}, \|\|I(X)-I^inf\|\|\_inf <= R^{-1.4}; \|\|W w^s\|\|\_A <= R^{-1+o(1)}, \|\|W w^s\|\|\_{A^1} <= n^C; small weighted sums; far tail (\|k\|>R^{1.5C_\*}) <= exp(-nF^{1.5}) | (mo:tail) 1435, (co:bounds) 4102, (tu:tw) 3069, D2-D7 | OK, see 1.2. |

### Section 10 (l.5193-6104)

| no. | lines | claim (short) | uses | verdict |
|---|---|---|---|---|
| D10 | 5199-5238 | the retained terms: P of degree <= n^2, transverse inputs of index >= n/8, cost <= nF^{10}; on them \|Delta\| <= exp(sqrt(C_*b+O(1))) | Prop. ca:nf 3845, (ca:delta) 3859 | OK. Every term of B has at least two transverse letters, so the minimum grade is finite and at most C_*b+O(1). |
| D11 | 5240-5269, (no:discard) | discarded terms <= exp(-nF^5), with DW_l on the output; without W on the output inputs below n/8 cost exp(-R^{1/2}) | D2, D9, Prop. ca:nf | OK. Degree e^{-cn^2}; remainder e^{-cn^{3/2}}; cost e^{-nF^{10}+O(C_*n)}; full cap e^{-bF^6}. W_out <= max W_in since the grade of a sum is at least the minimum. t/T_l >= R^{7/8-o(1)} for l <= n/8+O(1). |
| D12 | 5271-5296, (no:cut) | Prop. ar:testsprop(ii) applies at m=max(n_0,floor(n/20)) with rm=10max(m/U(m),u); 2j_0+1 <= F(b)^{30}max(b/U(b),u) | (ar:r) 2503, (ar:gap) 2507, Prop. ar:testsprop 2531 | OK, hypotheses verified one by one, see 1.3. |
| D13 | 5297-5330 | rules 1, 2, 3 (Hamiltonian terms; vector fields; marks in a block) | Prop. ar:testsprop(ii), (ge:block) 1141 | OK, see 1.3. |
| D14 | 5332-5367 | short lists: zero or >= 2 transverse occurrences per step; two = cancelling pair or a path of rows with horizontal heads; three (no horizontal counts) = one row | ge:leaves 1114, Lemma ge:forest 809 | OK; two cases not written in the text are excluded by the same leaf count, see 1.4. |
| D15 | 5370-5511, Prop. no:cforce | \|\|De^{Lambda*}Pi_aF(t,N)\|\|_1 <= R^{-2.6}; \|F_x(t,X)\| <= R^{-2.6} for horizontal classes of index <= .8n; c_new satisfies (we:c) | D2-D6, D9-D14, (ca:star) 3758, (co:bounds) | OK, see 1.5. |
| D16 | 5514-5586, Lemma no:latepair | matrix Q(Z) at a transverse class of step j: outside the step <= exp(-jF(j)^5); inside: diagonal O(R_j^{-1.96}), the prescribed rows with horizontal heads, error T_j^{-1}(e^{-j^{.6}}+j^C\|\|phi\|\|) | Prop. ar:testsprop(ii) at parameter j, cut in [j/4,j/3]; Prop. co:row 4140; (co:time) 4760; (co:bounds) | OK, see 1.6. |
| D17 | 5588-5898, Prop. no:compare | I_j(P_sF(t,X)-G) <= e^{-j^{.4}}, over all cells from entry to infinity | D9-D16, Section 3 weights | OK, see 1.7. |
| D18 | 5900-5990, Prop. no:response, (no:input), (no:deriv) | new responses and controls satisfy (we:respond)-(we:wdot); dY_new/dt=P_sF(t,X)+L^0(eta_new-eta) | Prop. mo:inverse 1470, D15, D17, (ca:star) | OK, see 1.8. |
| D19 | 5992-6104, (no:extforce), Prop. no:source | \|\|mu^{-1/2}ZMf_v\|\|_{L^2(l^2)}=o(1) for every Z with 1 <= Z <= e^{E/10}, Z=1 off the blocks of steps n/3 <= j <= 2n; summable entry data | D2, D9, D11-D14, D16 | OK, see 1.9. |

### Details

**1.1 Lemma we:product.** *Tail:* shell l<=J<l+1 has <= C2^l points; up to 4C_\*b+1 the l^2 norm is R^{4(p+1)C_\*+o(1)}; beyond, D^{-1} (even D^{-1/2}) decays with rate phi' >= 10(p+2)
per unit of J. *Shift:* if the weights differ, then <k_1> >= R^{4C_\*}/2 (the text writes the weaker R^{2C_\*}/2, which suffices), |k-k_1| <= n^2R^{1.5C_\*}, and the change of phi(J) is
<= Cn^2R^{1.5C_\*}(1+log<k_1>)/<k_1> <= R^{-C_\*/3}. *Product:* J(k) <= J_1+2log_2 d. Case J_1 <= 12C_\*b: increase C log(2d)F(12C_\*b+2log_2d)^{.3}, which is o(n) for d <= n^2 and <= Cd for d > n^2.
Case J_1>12C_\*b: (i) d>2^{J_1/12}: Cd; (ii) d <= 2^{J_1/12}, J_2 <= 2J_1/3: the relative change is <= 2^{-J_1/12}, so the increase is O(1); (iii) J_2>2J_1/3: log D(k_2) >= cJ_1F(J_1)^{.3},
half of it absorbs C log(2d)F^{.3} if log 2d <= c'J_1, otherwise Cd does. The constant C is absolute (Remark 1).

**1.2 Lemma we:basic.** Steps j<n are finished (t_j^+=1.2T_j<T_{j+1}), so W_l|w| <= CA_je^{-E}; for j>=n W_l=1. Sum: e^{-E}sum jA_j+sum_{j>=n}jA_j=R^{-1+o(1)}; first moment sum_{j<=C_\*b}jA_jR_j <= n^C.
Actions: index <= .8n: sum_{m>=n}T_mR_m^{-2.5} <= R^{-1.5+o(1)}; index > .8n: CA_{.8n}^2 <= R^{-1.6+o(1)}; c: R^{-1.45}; v: e^{-E}R^{O(C_\*)}; so <= R^{-1.4}. For unentered horizontal classes H=0 and the terminal action is
<= CA_j^2 with j>=C_\*b. Phase: sum_{m>=n}T_mR_m^{-1.4} <= R^{-.4+o(1)}. Far tail: a core with log|k| >= 1.5C_\*log R has j/F(j)^3 >~ C_\*n, hence cost >~ j/F(j) >~ C_\*nF(n)^2; tuning sites cost more; corrections have
the cap bF^6 or, on cores, L-log D >= cost. The weighted sums of (co:bounds) then give exp(-2nF^{1.5}).

**1.3 Use of the integer test (D12, D13).** At m=max(n_0,floor(n/20)): (1) errors: the small-position corrections (<= n^2 of them, |x| <= e^u, u <= b/F(b)^{2000}) and Delta give
|p_0|+|g_0| <= 2n^2e^{2u}+exp(sqrt(C_\*b+O(1))) <= e^{rm}, because m/U(m)=m^{1-o(1)}; U(m)^{-2} <= r <= F(m)^{-80} holds since u/m <= C/F^{2000}. (2) budget: nF(n)^{10}+O(C_\*n) <= mF(m)^{20}. (3) divisibility: heights have
v_2 >= n/16-O(1) >= n/40-10; at early steps all heights are multiples of 2^{n_0/2}. (4) forests: at most CU(m)^5 upper occurrences, below U^{100}. (5) (no:cut): j_0 <= 2F(m)^{20}rm=20F(m)^{20}max(m/U(m),u).
(6) marks have index <= C_\*b+2 and block steps are <= 2n, both <= m^2. *Rule 1:* the output is 0, which is neither a class position nor a core site, so all upper counts vanish. *Rule 2:* the three alternatives of the
test; the isolated site k_\* counts as a class. *Rule 3:* D=(input sign)*delta, |D|=D_0 not a square, so there is no extra site, the output is (xi_v',y) with |y^2-Y_v'^2|=D_0, that is, a point of the same block.
A small-position correction never sits on a core above the cut: such a core of step j has log|x| ~ j/F(j)^3 <= u, while j_0 >= 10F(m)^{20}u.

**1.4 Short lists (D14).** Let l_e be the row multipliers of one upper step. If all vanish, the direct counts vanish on every class. If not, delete the horizontal vertices: every component is a tree whose leaves are
transverse classes (every row keeps at least two transverse vertices), and at a leaf the row contribution +-l_e must be cancelled by a direct occurrence. *Two occurrences:* the two leaves are distinct classes with one
occurrence each; so there is one component, it is a path, all rows have degree two (horizontal heads), and |l_e|=1 along it. This also excludes "two equal signs on one class" and "a cancelling pair plus rows", which the text does not
mention. The heads are distinct (each horizontal class is the head of one row per step), so each must be matched by a class letter. *Three occurrences without horizontal letters:* rows with horizontal heads are excluded (the head could only
cancel against the adjacent step, which would need transverse occurrences there); so all rows have degree three, two of them would give at least four leaves; one row remains. *Parity:* each row contains 0 or 2 classes of A_j and 0 or 2 of B_j.
Exhaustive and random tests: script d2.

**1.5 Prop. no:cforce (D15).** (a) Replacing X by N costs R^{O(C_\*)}e^{-E}. (b) The output is horizontal, so transverse inputs of index < .9n may be dropped: W >= exp(R^{.08}). (c) *Who pays the output weight De^{Lambda*}.* Output |x| <= e^{2j_0}: by (no:cut)
and (we:lambda2) the weight is at most e^{.001b}=R^{.0029} times the weight of the largest small-position correction present. Probe: e^{.02n_0}=R_{n_0}^{.0577}. Extra core letter of step j: D e^{Lambda*} <= e^{L(x)}; for j <= C_\*b+2 this is R^{o(1)};
for j>C_\*b+2 no transverse class of the step is selected, all aggregate row multipliers of the step vanish, and either x occurs among the inputs or another copy of the same row supplies its weak letter, whose cost is at least cost(x) and whose phi(J) differs by
o(n). So one input pays, and it is an axial one. (d) *Sizes in powers of R (needed: < -2.6):* full cap -3.45; three transverse inputs -2.94; two and a correction -3.39; ordinary diagonal |w_k|^2 with the starred gain -2(.9)(.98)+.8(.98)=-.98: total
-2.82; path of horizontal rows: a head of index >= .9n must be an input (the old output has index <= .8n), total -2.84; extra core output of size > R^{.1}: margin e^{-cj/F} <= R^{-10}. (e) Time: (we:lambda1) and
sum_{n'>=n}T_{n'}R_{n'}^{-2.6}e^{.001(n'-n+1)}=O(R^{-1.6+o(1)}) <= R^{-1.45}.

**1.6 Lemma no:latepair (D16).** The list Z=b^inf+H contains no c and no v, so (co:bounds) applies and the test is used at parameter j itself, with errors only from Delta <= exp(sqrt(j+O(1))). Output: a class of the same absolute height in step j. Cancelling pair:
starred weight on the ordinary diagonal, R_j^{-2(.98)}. Path of length >= 2: two distinct heads are inputs, j^CA_j^2. One edge: the coefficient of the head is the row coefficient of Prop. co:row (one occurrence of the head); terms with two heads j^CR_j^{-2};
cost beyond 1.06j/F: j^CA_je^{-1.06j/F}=o(T_j^{-1}e^{-j^{.6}}), since T_jA_j=O(e^{j/F}) and the surplus is .06j/F(j) >> j^{.6}. The lemma holds at all later times because no time weight enters.

**1.7 Prop. no:compare (D17).** Weights: w~=w/W_l <= e^{1.4E}. (no:match) holds in all phases: the waiting response, the departure (weight e^{sigma/10}, amplitude <= Ce^{-sigma}), the last operation (4JE <= j^8J).
*Matching input:* a transverse output of step j has another transverse occurrence of the step among the inputs, with relative weight at least that of the output: equal while waiting; for an output in A_j (B_j) that still waits or departs, parity gives a second member of A_j (B_j);
one or common to the step otherwise. W_out <= product of the input W's.
*Cells n <= 8j, transverse output, only nominal inputs:* one input: row of Q(Z) (Lemma no:latepair; entries that violate the matching rule are in the discarded sum), or a term with c (R^{-1.45}). Two inputs: the prescribed row, or a horizontal letter of the step
(A_j^2), or c (A_jR^{-1.45}). At least three inputs: R^{-2+o(1)}. Total (no:tbound). Transverse inputs of index < n/16 lose against the output weight: exp(R^{.92}) against exp(R^{.89}).
*Horizontal output:* its class is an input (then two transverse factors R^{-2+o(1)}), or two transverse inputs of an incident step cover the weight; then the only term without a further small factor is the prescribed row; a further transverse factor
gives T_jA_jR^{-1+o(1)} <= e^{j/F-cj/C_\*}, a further head T_jA_j^2, a correction T_jA_jR^{-1.45}.
*One v:* reverse the orientation. v cannot sit on a transverse class of a step that has entered, nor (by the leaf rule) on an unentered class or a transverse nonclass site; only nonclass axial sites remain, and the matching input is still there. Factor left: e^{-E}R^{O(C_\*)}.
*Two or more v:* e^{-2E+1.4E}R^{O(C_\*)}.
*Cells n > 8j:* horizontal outputs by (no:cforce2): A_j^{-1}sum_{n>8j}T_nR_n^{-2.6}=R_j^{-11.8+o(1)}. Transverse outputs with >= 2 transverse inputs: one input has grade <= l and carries e^{-E}W_l^{-1}, another R^{-1+o(1)}; squared norm R_j^{-5+o(1)}. One transverse input: c or an axial v
(smaller than R^{-1}), or the row of Q(Z): exterior inputs of the same height give T_jA_j^{-1}exp(-jF(j)^5), using mu >~ 1/T_j.

**1.8 Prop. no:response (D18).** (no:input) = [P_sF(t,X)-G(Y)]+[G(Y^0)-dY^0/dt]+[quadratic part]. Second bracket: C(1+L_j)e^{-189L_j} and C exp(-j^8/3+O(E(T_j))). Third: at least two responses or controls, Cj^C max r_i^2; for t >= t_j^+ one of them is a
transverse response in L^2. Prop. mo:inverse gives O_j <= Cj^C(e^{-(j-1)^{.4}}+...+j^Cr_{j-1}^2) <= r_j=e^{-j^{.2}}. (no:deriv) follows by adding dY^0/dt. Derivatives: dH/dt in A^1: one input carries the first moment (n^C), a transverse factor remains: R^{-1+o(1)} <= R^{-.8};
old classes R^{-2.6+o(1)} <= R^{-2.5}; dw/dt: two transverse inputs R^{-2+o(1)}, one transverse input R^{-1-.784+o(1)} <= R^{-1.6} (starred norm, first coordinate >= cR^{.8}; lower outputs are suppressed by W_l).

**1.9 Prop. no:source (D19).** f^(2) (at least two v): e^{E_1}Z R^{O(C_*)}e^{-2E} <= e^{-.8E}, sum_nT_n^2e^{-1.6E(T_n)}=o(1). f^(0) with all transverse inputs of index >= n/8: the output class would be selected, so only discarded terms remain. One input of index i < n/8: if a second one has index <= n/4,
extra e^{-E}; if the others are > n/4, the output has exactly the grade l=i+O(1), Z=1, mu^{-1} <~ T_l <= R^{1/8+o(1)}, squared norm on the cell T R^{1/8-2+o(1)}=R^{-7/8+o(1)}; if it is the only one, c gives R^{-1.45}, and without c the column bound of Lemma no:latepair gives
CT_iA_ie^{-iF(i)^5} for the whole tail t > T_{8i}. A horizontal output needs two inputs of the lowest grade, so it is in the second case. D on the output is 1 or is paid by the far tail. Entry data: |y| <= r_jA_je^{-1.4E(a(j))} and ZM <= e^{1+1.1E}, so <= j^CA_je^{-.3E(a(j))}.

## 2. Completeness: outputs against number of exterior inputs

The transformed Hamiltonian is h(I)+sum|k|^2|w|^2+B, B=P+R, and every monomial of B has at least two transverse letters. h(I) and the kinetic part are removed exactly by the rotations (D8). So the field dB is all that has to be distributed.

| Output site | no v (field at N) | exactly one v | two or more v |
|---|---|---|---|
| selected transverse class | Prop. no:compare: one, two, >= three transverse inputs, each with or without c | Prop. no:compare, l.5803-5846 and l.5875-5897 | Prop. no:compare, l.5798-5802 |
| selected horizontal class | Prop. no:compare, l.5753-5791; (no:cforce2) for index <= .8n | same | same |
| nonclass axial site (Pi_a), probe included | equation for c, Prop. no:cforce | linear part of (ex:linear) | f^(2) in (no:extforce) |
| horizontal class not yet entered | f^(0), Prop. no:source | (ex:linear) | f^(2) |
| transverse class not yet entered, transverse nonclass site | f^(0), Prop. no:source | (ex:linear) | f^(2) |

At a fixed point the pieces add up without overlap: on Pi_a, d(c+v)/dt=Pi_aF(t,N)+Pi_aF'(t,N)v+Pi_a f^(2)=Pi_aF(t,X); elsewhere in Pi, dv/dt=F(t,X); on selected classes (no:deriv) with eta_new=eta gives dY/dt=P_sF(t,X). Section 12 (l.7306-7318) uses exactly this.
Products with c are inside "field at N" (c is a part of N), so there is no separate c-v or c-c term. The remainder R of the normal form is part of B in every entry of the table. No term of B is purely axial, so c is never forced by axial letters alone.

## 3. Phases

1. No statement of l.4798-6105 integrates by parts in t or divides by a phase. The only exact phases used are those of (co:time): by (tu:direct) the phase of an active packet equals the prescribed frequency exactly, and the moving part phi changes it by at most n^C\|\|phi\|\|_inf.
2. Upstream divisions, read for this purpose: Prop. ca:nf divides only terms with \|Delta\| > D_m=exp(sqrt m), m >= n_0 (l.3845-3868, 3961-4017); Appendix B divides by (n-m)(n+m) with \|n-m\| >= 1, \|n+m\| >= L, and by \|k\|^2+\|k'\|^2 >= L^2. All are bounded below by a number that grows with n_0. Part C confirms this.
3. What replaces small divisors in Part D: terms with \|Delta\| <= D_m are kept in P. If their kinetic error is absorbed in g_0, the integer test says that they are rows, diagonals, or have more small factors. So a near-resonance that is not in the list of Section 1.4 would contradict Prop. ar:testsprop(ii), not Part D.

## 4. Sums over the steps and over time

| Where | Sum | Result |
|---|---|---|
| D9, actions of old classes | sum_{m>=n}T_mR_m^{-2.5} | R^{-1.5+o(1)} |
| D9, phase | sum_{m>=n}T_mR_m^{-1.4} | R^{-.4+o(1)} |
| D15, c | sum_{n'>=n}T_{n'}R_{n'}^{-2.6}e^{.001(n'-n+1)} | R^{-1.6+o(1)} |
| D17, on [a(j),t_j^+] | T_jR_j^{-1.96}; sum_{n>=max(n_0,j/C_\*-1)}n^CT_nR_n^{-1.4}; n^C(e^{-j^{.6}}+R_{j/C_\*}^{-.3}) | R_j^{-.96+o(1)}; Ce^{-cj/C_\*}; both << e^{-j^{.4}} |
| D17, on [t_j^+,inf), n <= 8j | T_j times the supremum of (no:tbound), (no:match) gives the L^2 norm; at most 8j+1 cells | R_j^{-.4+o(1)}+j^Ce^{-j^{.6}} |
| D17, n > 8j | A_j^{-1}sum T_nR_n^{-2.6}; T_jA_j^{-2}sum T_nR_n^{-2+o(1)}; T_jA_j^{-1}e^{-jF^5} | R_j^{-11.8+o(1)}; R_j^{-5+o(1)}; negligible |
| D17, terms with v or with finished steps | sum_n e^{Cn}e^{-cE(T_n)} | negligible, F(n_0) >> C_*/C_E |
| D18 | \|i-j\| <= 1 only | j^C factors against e^{-j^{.2}} |
| D19, f^(2) | sum_{n>=n_0}T_n^2e^{-1.6E(T_n)} | o(1) |
| D19, low inputs | sum_n R_n^{-7/8+o(1)}; sum_{i>=n_0} i T_iA_ie^{-iF(i)^5} | o(1) |
| D19, entry data | sum_{j>C_*n_0} j^CA_je^{-.3E(a(j))} | o(1) |

The initial cell [0,T_{n_0}) has length T_{n_0} and is included everywhere with n=n_0. The numbers of steps present at time t is <= C_\*b(t)+1, so all counts are polynomial in n. The constants C, c do not depend on n; they may depend on C_\*, C_E and are beaten by F(n_0) or n_0.

## 5. Interfaces

### (i) Taken from other parts, with the hypotheses needed here

| From | Needed form | Used at | Hypotheses checked here |
|---|---|---|---|
| A: ge:leaves 1114, Lemma ge:forest 809, ge:rigidity 1035 | in an upper step nonzero multipliers give >= 2 transverse leaves; at most U^{100} rows form a forest; parity on A_j, B_j | 5296, 5332-5367 | number of upper classes <= CU(m)^5 |
| A: (ge:block) 1141 | D_0 is not a square; index and grade of the points of a block generated at step j are j+O(1); O(j) points | 5314-5330, 6005, 6062 | steps n/3 <= j <= 2n and >= n_0 |
| A: (mo:units), (mo:row), weights 1377-1470 | definitions; t_j^+ < T_{j+1}; W_l=1 during a step (B_0 large) | 4988 ff., 5588 ff. | - |
| A: Prop. mo:inverse 1470 | O_n <= Cn^C sum_{\|j-n\|<=1}I_j; response at entry <= that times exp(-min(L_n,1.4E(a(n)))); eta_{H_n}(T_n)=0 | 5908, 5953, 6099 | forcing (no:input) of finite norm; linearization at the reference |
| B: (sc:scales), (sc:cost), F, U 1774-1978 | see Section 6 | 4902-4975, 5150-5168 | - |
| B: Prop. ar:testsprop(ii) 2541-2567 | with errors (ar:r), budget mF(m)^{20}, divisibility 2^{floor(m/2)-10}, one height replaced in a block; also cut in [m/4,m/3] with r=F^{-80} | 5271-5330 (m=max(n_0,floor(n/20))), 5545 (m=j) | Section 1.3; marks of index <= C_*b+2 <= m^2; block steps <= 2n <= m^2 |
| B/F: (tu:tw) 3069 | \|d chi_j/dI_k+1_{j=k}\| <= C\|\|I\|\|(1+\|j-k\|)^{-2}: chi is Lipschitz in the sup norm | 5184 | I small in l^1 |
| B: Prop. tu:fit 3494 | terminal amplitudes for any terminal class actions with radii <= C delta_jA_j on the private classes and H_j and controls <= 1 | 5010-5019 | responses CA_je^{-(j-1)^{.2}}=o(delta_jA_j) |
| C: Prop. ca:nf 3845, (ca:star) 3758 | \|Delta\| <= e^{sqrt m} on P, R <= e^{-cm^{3/2}}, >= 2 transverse letters in every term of B, starred norm with a marked axial letter costing <p>^{.98} | 5206, 5234, 5476, 5558, 5985 | small A^{.98} norm of the axial list (D9) |
| C: (co:bounds) 4102, Prop. co:row 4140, (co:time) 4760 | row coefficients for the list b^inf+H(t), H entries bounded by CA_j, zero before entry; error g_je^{-j^{.7}}, phase error j^C\|\|phi\|\|; reflected triples | 5148, 5520-5586, 5706-5718, 5774-5779 | c and v are not in the list; donors obtained by differentiation in the head |

Parts A, B, C, F report these statements as checked in this form (their reports as of 17:55 UTC). Part C, Section 4(ii), and Part B, remark R2, mention the uses in my lines and agree with them.

### (ii) Supplied to other parts, in the form verified

| Supplied | Quoted at | Agreement |
|---|---|---|
| (we:Dprod), (we:Dtail) for D^{-1} and D^{-1/2}, (we:shift) for degree <= n^2 and other inputs <= R^{1.5C_*} | 6306-6307, 7211, 7446, 7544, 7674 | yes. 6307 also needs the inequality with input and output exchanged; it holds, since k_1=k-(others) and D is even |
| (we:moment) for x != k_\*, and k_\*^p <= C_pR^{p/10} | 6512, 7544, 7673 | yes, the probe is treated separately at 6513 |
| trial set (we:respond), (we:Hdot), (we:wdot), (we:c), (we:v), (we:mu) | 6134, 6502-6564, 6692, 6795, 6851, 6986, 7128, 7150, 7183, 7197, 7207, 7422, 7446, 7544-7545, 7673-7675 | yes |
| Lemma we:basic: \|\|phi\|\| <= R^{-.3}, actions R^{-1.4}, (we:ws), far tail exp(-nF^{1.5}) | 6310, 6339, 6363, 6738, 7215, 7318, 7542 | yes. At 6503-6506 only the difference of the actions of X and N is used, O(e^{-E}n^C) |
| rule 3 and (no:discard) for columns and rows with one block mark | 6316-6334 | yes; same m, same range n/3 <= j <= 2n |
| Prop. no:cforce, (no:cout) | 7186-7192, 7220-7222, 7307 | yes |
| Prop. no:response, (no:input), (no:deriv) | 7188-7191, 7306 | yes |
| (no:extforce), Prop. no:source for every Z with 1 <= Z <= e^{E/10}, Z=1 off the blocks with n/3 <= j <= 2n | 6120, 6252, 6976, 7117, 7132, 7309 | yes; (ex:Zprop) 6233 supplies exactly these two properties |

## 6. Parameters: every inequality used

Order of choices: small amplitudes eps, eps_0, eps_* and the absolute constants C_E, B_0, C_* (geometry and (mo:gain) only); graphs; B_N, C_N with their thresholds; F; last n_0 (l.1811-1853). Everything called o(1) below is as n_0 -> infinity, with all earlier choices fixed.

1. F -> infinity, F=O(log log), uF'(u)=o(1), F(y)/F(x) -> 1 on [x^{1/2},x^2]; U=F^{F^{30}}=x^{o(1)}, U(y)/U(x) -> 1 on [x/U^{100},xU^{100}], U^{100} <= k_0.
2. 10^{-5}(F^{30}-2000) >= F^6 (D3); 10^{-5}/log F <= .001 and F^6 >= CC_\*F^{.3} (D4); 30\*10^{-5} <= .001 (D5); F^6 >= 1.4pC_\* for the fixed p used, F^2 >= C_p on cores (D6); C_\*F^{.3}=o(C_EF) (D1).
3. phi'(4C_\*b) >= 10(p+2) (D2); C_\* > 5 enough for (we:shift) as used at 6305.
4. C_\* > 100C_E, so L_j >= 1.4E(a(j)) (D19); 1.4C_E >= 1, so the waiting weight reaches e^{L_j} before T_j (D17); B_0 large, so W_l=1 on the classes of step j until t_j^+ (Parts A and E want B_0 a little larger than l.1394-1395 says; this does no harm here).
5. C_EF(n_0) >= 10\*C\*C_\* (every factor e^{-E}R^{O(C_\*)}, D9, D15, D17, D19); F(n_0) >= 28C_\* or so (core cost e^{.97C_\*b/F} <= R^{.1} at an output, D15; T_jA_jR_{j/C_\*}^{-1}=e^{j/F(j)-cj/C_\*}, D17); n_0^{.6} >> C_\* (e^{-cj/C_\*} << e^{-j^{.4}}).
6. T_n=R_n^{1+2.8854/F(n)}, so the "o(1)" in the exponents is below the margins of item 10 only if F(n_0) is large: F(n_0) > 29 for the time sums (l.5176, 5188) and, with the numbers of the text, F(n_0) > 169 for the height weight exp(R^{.89}) at l.5651 (.875+2.525/F < .89). Part E needs F(n_0) > 5771 at another place.
   Since U(n_0)=F^{F^{30}}=n_0^{o(1)}, this already means log n_0 > 10^{67}. This is allowed (n_0 is chosen last), but the result is purely qualitative.
7. m=max(n_0,floor(n/20)): U(m)^{-2} <= r <= F(m)^{-80}; m/U(m) >> sqrt(C_\*b); nF(n)^{10}+C_\*n <= mF(m)^{20}; 40F(m)^{20}max(m/U(m),u)+1 <= F(b)^{30}max(b/U(b),u); n/32 >= n/40.
8. Cost margins: .3 < (log 2)/2; 1/5000 < 1/1000; .97 < .98; .02 < (log 2)/20 (k_\* ~ R_{n_0}^{1/10}); e^{.02n_0} <= R_{n_0}^{.06}; .0008/F >> F^{-2.7} (phi(J) on cores); B_{N(j)} >= U^{1000}.
9. .06j/F(j) >> j^{.6} (D16); n^Ce^{-(n-1)^{.4}} <= e^{-n^{.2}} with the exponent C of Prop. mo:inverse (Part A finds C > 2000) (D18).
10. Exponents of R (exact arithmetic, script d1; "needed" on the right): -1.5, -1.6, -1.45 < -1.4; -.4 < -.3; -3.45, -2.94, -3.39, -2.82, -2.84 < -2.6; -1.6 < -1.45; -2.6 < -2.5; -1 < -.8; -1.784 < -1.6; height weights .1 > .08, 7/8 > .8, 7/8 < .89 < .92 < 15/16;
 -7/8 < 0; -.9 < -.8; 1.1-1.4=-.3. Smallest margin .05 (contribution of c to the actions, l.5181), and .015 in the height weights (l.5651).
11. Hierarchy of the small functions of j: e^{-j^{.7}} (row), e^{-j^{.65}} (time), e^{-j^{.6}} (late pairs), e^{-j^{.4}} (comparison), e^{-j^{.2}} (responses), then delta_j=j^{-10}. Each absorbs j^C times the previous one.

No parameter of Part D is chosen in terms of a later one.

## 7. Attempts to break the argument

* *Early cells.* A class of step j lives from T_{j/C_\*} on, in cells n much smaller than j, where R_n^{-1.4} is much larger than anything of size R_j. The sum starts at n=j/C_\*-1 and gives e^{-cj/C_\*}, still far below e^{-j^{.4}}. OK.
* *Late cells.* For n >> j the estimate at parameter n says nothing about step j (its error exp(-nF^5) is fine, but transverse inputs below n/8 are not covered by the test at m ~ n/20). The paper changes to parameter j (Lemma no:latepair); its bound has no time weight, so it is valid
 for all t, and the time integral converges because of (no:match) and mu >~ 1/T_j. OK.
* *Unequal weights inside a step* (A and B keep e^{L_j} after T_j, M and R do not). A term M x (axial) -> A would be weighted by e^{L_j} without compensation. It is excluded by parity, up to exp(-jF^5). OK.
* *Weight Z.* A low transverse input with a high one could hit a block with Z>1. The output has the grade of the low input, < n/3-O(1). OK.
* *Outputs at classes that have not entered.* They need a transverse occurrence in a step that has not entered. For H_{j+1} the incident steps are j and j+1, and a(j) <= a(j+1), so this class enters with the first of them. OK.
* *Large output weight e^{bF^6} at an axial site of a far core.* Paid by the same copy or by the weak letter of another copy of the same row; if neither were present the count of the row could not vanish. OK.
* *Accumulated factors R^{o(1)}C^d.* The R^{o(1)} is lost once per estimate, not once per letter; C^d is absorbed by the small ball. If C depended on F there would be a circle, because the amplitudes are fixed before F; it does not (Remark 1).
* *Double counting between the rows of the model and the diagonal terms, or of reflected rows.* One pair of letters determines the third by momentum; script d3 finds each prescribed row exactly with its reflections and donor choices.
* *Unlisted low-degree resonances.* Exact search over all triples and pairs of class sites with up to two packets in small examples of the real geometry (script d3): nothing outside the rules.
* *Time regularity.* Entry times give jumps only in the splitting X=N+v, not in X; c_new is an integral over [t,infinity) and needs no condition at t=0. OK.

## 8. Remarks (no statement changes)

1. l.4838, 5252: the constant C in (we:Dprod) is absorbed by the smallness of the amplitudes, which are fixed before F. So C must not depend on F. This is true: in each case where C^d is used one has d > n^2 >= n_0^2 or log d >= c n_0, and F(u)=o(log u); since n_0 is chosen last, C can be taken absolute. One sentence should say it.
2. l.4861: the weights can differ only if <k_1> >= R^{4C_\*}/2; the text has R^{2C_\*}/2. Weaker, true, and enough. (Part E noticed the same.)
3. l.5341-5367: the cases "two occurrences of the same sign on one class", "a cancelling pair together with nonzero rows" and "three occurrences, one of them on an interior class of a path" are not mentioned. The leaf count excludes them (Section 1.4).
4. l.5649-5658: when the cutoff is lowered from n/8 to n/16 the divisibility needed at m=floor(n/20) must be checked again: v_2 >= n/32-O(1) >= n/40-10. OK.
5. l.5209-5215: a small-position correction may sit on a core site. It is then below the cut (Section 1.3), so it does not disturb the counts of upper cores. Not said in the text.
6. l.5388, 5795, 5843, 6033: the factors e^{-E}R^{O(C_\*)} need C_EF(n_0) >> C_\*. The text says only at l.1853 that lower bounds on F(n_0) are imposed last. Since C_\* > 100C_E, F(n_0) must exceed 1000 times an absolute constant; see also item 6 of Section 6.
7. l.5803-5806: "use Hamiltonian symmetry to interchange the endpoints" concerns only the momentum and energy tests; the weights are estimated in the original orientation. The text says so, but the two uses are easy to confuse.

## 9. Computer checks (support only)

* `d1_exponents.py/.out`: all exponent inequalities of Sections 9 and 10 (exact fractions; interval arithmetic where log 2 enters). All hold.
* `d2_shortlists.py/.out`: the short-list rules of l.5332-5367 on the universal cover of the row graph, both cases pi_n=1, 2: exhaustive up to 4 rows (27,054 and 39,390 configurations of rows and multipliers) and 80,000 random trees and long paths for each case (paths of up to 41 rows). All assertions hold.
* `d3_resonances.cpp/.out`: the real classes, rows and offsets of Section 2 (n_0=100, one or two steps, 4 or 8 copies, random offsets that solve (ge:linear), integer arithmetic). Search for all near-resonances r=k_1+k_2-k_3+P, r=k_1+-k_2+P, with k_i any class sites, r any lattice site, P a sum of at most
 two packets plus an integer error <= 2. Result: Section 9.1.

### 9.1 Result of d3

Every near-resonance found is of a kind predicted by the rules of Sections 1.3 and 1.4: an ordinary diagonal or a pair cancellation, a prescribed row, or two rows that share classes, always with the packets that belong to these rows.
"Unexplained" means: |r|^2 minus the signed squares of all inputs (the letters of the packets included) is within the tolerance, but no such explanation exists.

| h | steps | seeds | packets | kinetic error | triples tested | near-resonances | unexplained |
|---|---|---|---|---|---|---|---|
| 4 | 1 | 1, 2, 3, 4 | up to 2 | <= 1024 | 1,058,496 each | 91,232 each (0/1/2 packets: 86,336/1,440/3,456) | 0 |
| 8 | 1 | 11 | up to 2 | <= 256 | 8,463,104 | 355,520 (345,728/2,880/6,912) | 0 |
| 8 | 2 | 12 (two choices of offsets), 13, 14 | up to 1 | <= 256 | 47,275,904 each | 1,308,544 each (0/1 packets: 1,302,784/5,760) | 0 |

"Triples tested" are those whose leading parts are resonant. For all others the leading term const\*R^2 of the kinetic error is not zero and dominates the rest, so they are excluded.
The two-letter tests agree exactly with the row count. For h=8 and two steps (576 rows): r=k_1+k_2+P has 1,152=576\*2 solutions (each row and its reflection); r=k_1-k_2+P has 7,904=5,600+576\*2\*2 solutions: k_1=k_2 with |r| <= 2 on the axis (1,120 sites times 5 integer errors), and the rows (row, reflection, choice of donor).
For h=4 (144 rows): 288=144\*2 and 2,016=1,440+144\*2\*2. For h=8 and one step (288 rows): 576=288\*2 and 4,032=2,880+288\*2\*2. No solution has exactly one transverse letter (output included), as the parity and leaf rules say.

Limits of this test. It covers inputs of at most three class letters and two packets (one packet for two steps), a few random choices of the offsets, and only small examples (R=2^{50}). One run (h=8, one step, kinetic error 1024) hit its time limit and was repeated with 256. With offsets drawn from a small range (512 or 8192 values) a few choices gave additional hits. I traced each of them to an accidental equality
between the offsets of two unrelated classes (for example a P class with an H class); the classes involved changed with the random choice. In the paper the integer offsets are chosen so that no two of them agree (Lemma 2.2, Prop. 5.2(i)). With 32,768 values, as in the table, none occurred.

## 10. What this audit shows and does not show

It shows that, if the statements in Section 5(i) hold in the quoted form, then every statement of l.4798-6105 holds, with constants uniform in n and on the trial set, for n_0 large. It does not check those imported statements (Parts A, B, C, F do) nor the use made of Part D in Sections 11 and 12 beyond the comparison
of the quotations (Part E). The computer checks are finite tests; they are not part of the proof.
