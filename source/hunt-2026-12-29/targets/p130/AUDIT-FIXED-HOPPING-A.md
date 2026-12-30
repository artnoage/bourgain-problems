*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`, Sections 2 and 3; the other sections are the subject of `AUDIT-FIXED-HOPPING-B.md`, `AUDIT-FIXED-HOPPING-C.md` and `AUDIT-FIXED-HOPPING-D.md`. The five optional changes of wording in Section 8 are carried out in the published version. The programs are in `checks/fixed-hopping-audit-a`. sha256 of the original report: 804cb40c3499f88f24305fcfcb86967e76b769e4da936309e36eb068abe8a3e7.*

# Audit A of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`: Sections 2 and 3 (Lemmas 1 to 4, Propositions 1 and 2)

Object: the audited version of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`, 144649 bytes, sha256 `785bb065b9dfa6fc87026ecb99121eb422365fd35c7cbbf8e51efbc3c8c089b6` (checked). I read the whole text once and audited Section 2 (localisation in finite volume) and Section 3 (combinations of two and of four eigenvalues). Equation numbers are those of the text. \(C\ge1\) and \(c>0\) depend only on \(W\).

## 1. Verdict

| Item | Verdict | Details in this report |
|---|---|---|
| Lemma 1 (Kunz and Souillard, all finite intervals) | VALID | 2.1 |
| Lemma 2 (all eigenvectors at once, labels) | VALID | 2.2 |
| Lemma 3 (Wegner, Minami, smallest gap) | VALID | 3.1 |
| Lemma 4 (gradient of a combination of four eigenvalues) | VALID | 3.2 to 3.5, second derivation in 4 |
| Remark after Lemma 4 (periodic potential) | VALID | 3.6 and 5 |
| Proposition 1 (all combinations in a box) | VALID | 3.7 |
| Proposition 2 (hypothesis (H) for \(d=1\)) | VALID | 3.8 |
| **Sections 2 and 3 as a whole** | **VALID** | |

I found no error and no gap, and no correction is necessary. Section 8 lists five optional changes of wording.

The verdict rests on four things:

* every line of both sections was derived again by hand, in two separate passes;
* the algebra of Section 3.2 was checked exactly by computer, with an explicit formula for the error term in (3.9);
* the critical step, Lemma 4, has a second derivation by another route (Section 4);
* attempts to break each statement failed (Section 6). They included small \(W\), periodic and constant potentials, and a numerical search for initial values that make the event (3.8) in Step 2 as probable as possible.

## 2. Section 2 of the text, line by line

### 2.1 Lemma 1

**Change of variables.** Dividing the eigenvalue equation at the site \(k\) by \(\varphi(k)\) gives \(V_k=\lambda-z_k-z_{k-1}^{-1}\), without \(z_{k-1}^{-1}\) for \(k=1\) and without \(z_k\) for \(k=n\). These are the formulas of the text. Every \(V\) has \(n\) simple eigenvalues, so it has exactly \(n\) preimages if no eigenvector has a zero. \(\varphi(1)\) and \(\varphi(n)\) are never \(0\). If \(\varphi(k)=0\) with \(1<k<n\), then \(\lambda\) is a common eigenvalue of the two blocks. The resultant is not the zero polynomial (potential \(0\) on one block and \(10\) on the other gives disjoint spectra). So the exceptional set is a null set.

**Jacobian.** The column of \(z_k\) has the entries \(-1\) in row \(k\) and \(z_k^{-2}\) in row \(k+1\). With \(\mathsf w_{k+1}=z_k^2\mathsf w_k\) the weighted sum of the rows is \((\sum\mathsf w_k,0,\dots,0)\). Putting it into the last row multiplies the determinant by \(\mathsf w_n\), and the rest is triangular with diagonal \(-1\). So the modulus is \(\mathsf w_n^{-1}\sum\mathsf w_k=\varphi(n)^{-2}\). It never vanishes, so the change of variables holds on the whole open set. I also checked it symbolically for \(n=2,\dots,6\).

**Range.** There is no restriction on \(z\). The factor \(\prod\varrho(V_k)\) forces \(V\in[0,W]^n\), hence \(\lambda\in[-2,W+2]\).

**First, middle and last factors.**

* \(\varphi(n)^{-2}|\varphi(x)\varphi(y)|=|\varphi(x)/\varphi(y)|\,\varphi(y)^2/\varphi(n)^2\) is the product given in the text.
* The variables \(z_1,\dots,z_{x-1}\) have weight \(1\) and give \(T_0^{x-1}g_1\). The variables \(z_x,\dots,z_{y-1}\) have weight \(|z|^{-1}\) and give \(T_1^{y-x}\).
* For \(y<n\) there remain \(n-y\) variables with weight \(z^{-2}\) and the \(n-y\) densities \(\varrho(V_{y+1}),\dots,\varrho(V_n)\). After \(\zeta=z^{-1}\), and in the order \(\zeta_y,\zeta_{y+1},\dots\), each variable occurs at its turn only in \(V_{k+1}\), with the coefficient \(-1\). So every integral is \(1\).
* For \(y=n\) the last integral is \((T_1g_{n-1})(0)\), since \(V_n=\lambda-0-z_{n-1}^{-1}\).

**(2.3).** \(\sup T_1g\le\|\varrho\|_2\|g\|_2\) and \(\|g_x\|_2\le\|\varrho\|_2\) for all \(x\ge1\). The constant is \((W+4)\|\varrho\|_2^2=(W+4)/W\).

**Contraction, for every \(W>0\).**

* \(|\hat\varrho(k)|=|\sin(kW/2)/(kW/2)|\) is continuous, less than \(1\) for \(k\ne0\), and tends to \(0\) at infinity. So \(\delta_1>0\) for every \(W>0\), and \(1-|\hat\varrho|^2\ge\delta_1\) for \(|k|\ge\frac18\).
* If \(\|T_1^2g\|^2>1-\delta\), the parts of \(\mathsf Jh\) and \(\mathsf Jg\) with frequencies \(|k|>\frac18\) have norm at most \(\frac1{10}\). The bound for \(\mathsf Jg\) passes to \(h=\mathcal C\mathsf Jg\), because \(\mathcal C\) only multiplies by \(\hat\varrho\) and a phase and reflects \(k\).
* The low-frequency part has norm at most \((2\kappa/\pi)^{1/2}=0.2821\) in \(L^2([-1,1])\). The sum is \(0.3821<0.39\).
* \(\mathsf J\) exchanges \([-1,1]\) and its complement, so \(\|h\|^2<2\cdot0.39^2=0.3042<\frac12\). This is a contradiction, since \(\|h\|^2>1-\delta\).
* \(\lambda\) enters only through a phase, so \(\delta\) depends only on \(W\).

**Conclusion.** \(\|T_1^k\|\le(1-\delta)^{(k-1)/4}\) with \(k=y-x-1\) gives (2.2) with \(e^{-\gamma}=(1-\delta)^{1/4}\) and \(C=\frac{W+4}W(1-\delta)^{-1/2}\), for all \(n\) and all \(x,y\). The case \(x=y\) is trivial.

### 2.2 Lemma 2

**From the mean value to all eigenvectors.** Markov's inequality for each pair \((x,y)\) gives at most \(Ct^{-1}w_y^{-2}(1+|x-y|)^{-2}\). The sum over \(\mathbb Z^2\) is finite, so the probability is at least \(1-C/t\), uniformly in \(N\). On this event (2.6) holds for all eigenvectors at once, because its left side is a sum over all \(j\).

**(2.7) and (2.8).** (2.7) uses only that \(|\varphi|\) is maximal at \(\bar x\). With \(R=C\log(tw_{\bar x})\) at least half of the mass lies in \(|x-\bar x|\le R\), so \(\mathsf m\ge(C\log(tw_{\bar x}))^{-1}\). In (2.8) the factor \(\mathsf m^{-1/2}\) and the polynomial \((1+r)^2\) are absorbed by \(tw_{\bar x}\) and by half of the rate. The fourth moment is at least \(\mathsf m^2\ge(tw_{\bar x})^{-1}\). All this holds for \(t\ge t_0(W)\). Since \(\sum_j\varphi_j(x)^2=1\), at most \(C\log(tw_x)\) eigenvectors have \(\bar x=x\).

**Counting (2.9).** \(\mathsf P_y\) is the full mass of the eigenvectors with \(\bar x\le y\).

* The sites \(x\le y+R_y\) carry at most their number, which is at most \(y+N+1+R_y\).
* For the other sites, \(w_{x'}\le w_y(1+|x'-y|)\) gives \(C(tw_y)^7e^{-\gamma R_y}\sum_r(1+r)^7e^{-\gamma r}\). Since \(e^{-\gamma R_y}=(tw_y)^{-8}\), this is at most \(C/(tw_y)\).
* The reflected argument is correct. After reflection \(\bar x\) is the largest maximal point, but (2.8) holds for every maximal point.
* The end cases \(y=-N\), \(y+R_y>N\) and \(y=-N-1\) are correct.

**Labels.** Ordering by \(\bar x\) and numbering by \(-N,\dots,N\) is a bijection by construction. \(x_j=y\) means \(\mathsf P_{y-1}<j+N+1\le\mathsf P_y\), and (2.9) at \(y-1\) and at \(y\) gives \(-R_y-\frac32<j-y\le R_y+\frac12\).

**(2.4) and (2.5).** From \(1+|x_j-j|\le(tw_{x_j})^{1/3}\) one gets \(w_{x_j}\le w_j^{3/2}t^{1/2}\le(tw_j)^2\), so \(tw_{x_j}\le(tw_j)^3\). The exponents are \(3+4=7\), then \(8\) (this absorbs \(e^\gamma\), as \(\gamma\le1\) and \(t\ge e\)), then \(3\cdot8=24\); and \(3\) for the fourth moment.

## 3. Section 3 of the text, line by line

### 3.1 Lemma 3

* The \(E_i(\mathsf s)\) are nondecreasing and interlace, so \(\sup E_i\le\inf E_{i+1}\) and (3.1) holds. Dividing by \(W\) gives the first estimate.
* \(N_I(H)\le1+N_I(H^{x,\tau})\) is correct for every kind of interval (open, closed, half-open). A rank-one perturbation changes the number of eigenvalues in a half-line by at most one, and monotonically.
* \(H^{x,\tau}\) does not depend on \(V_x\) and has the same law as \(H\). So the expectation factorises, after \(N_I-1\le N_I(H^{x,\tau})\) has been multiplied by a nonnegative quantity.
* Covering: the closed intervals \([-2+kg,-2+(k+2)g]\) have the property that is claimed, and there are at most \((W+4)/g+1\le C/g\) of them for \(g\le1\).
* The result is \(\frac12\cdot\frac Cg\cdot(2ng/W)^2=Cn^2g\).

### 3.2 Lemma 4, Step 1

(3.4) to (3.7) are exact identities. I derived them by hand and checked them in exact rational arithmetic on 6400 random instances (all patterns, \(k\le3\)).

Which quantity depends on which \(V_z\), if (3.3) is solved from the left to the right:

| Quantity | Depends on \(V_z\) with |
|---|---|
| \(\psi_i(x)\), \(S^k(x)\) | \(z\le x-1\) |
| \(C^k(x)\), \(\beta(x)\), \(\beta'(x)\) | \(z\le x\) |
| \(c,c',c''\), hence all coefficients in (3.9) | \(z\le y-1\) |
| the event (3.8) for the group \(y-3,\dots,y+2\) | \(z\le y+1\) |

The table agrees with the text. It was also tested by changing \(V_z\) to the right of the stated range.

### 3.3 Lemma 4, Step 2

**(a), all five sites.** For \(x+1\in\{y-3,\dots,y+1\}\), (3.6) uses \(S^0(x+1)\) and \(S^0(x+2)\), so only sites in \(\{y-3,\dots,y+2\}\), and (3.3) only at \(x+1\). Hence \(|\beta(x)V_{x+1}+\beta'(x)|\le C(1+W^2)\kappa\). If \(|\beta(x)|\ge\kappa_1\), then \(V_{x+1}\) lies in an interval of length at most \(C\kappa/\kappa_1=C\kappa_2^2\), whose ends depend on \(V_z\), \(z\le x\). If \(|\beta(x)|<\kappa_1\), (3.7) gives \(|C^0(x+1)|\le\frac12\kappa_1+CW\kappa\).

**(b), every index.** All seven bullet points are correct:

| Bullet | Relation and site \(z\) | What it needs | Result |
|---|---|---|---|
| 1 | (3.4), \(k=0\), \(z=y-2,\dots,y+1\) | \(S^0\) at \(y-2..y+1\), \(C^0\) at \(y-3..y+1\) | \(S^1=O(\kappa_1)\) |
| 2 | (3.5), \(k=0\), \(z=y-2,\dots,y+1\) | \(C^0\) at \(y-3..y+1\), \(S^0\) at \(y-3..y+2\) | \(C^1=c+O(\kappa_1)\) at \(y-3..y+1\) |
| 3 | (3.4), \(k=1\), \(z=y-2,\dots,y+1\) | \(S^1\) at \(y-2..y+1\), \(C^1\) at \(y-3..y+1\) | \(S^2=2c+O(\kappa_1)\) |
| 4 | (3.5), \(k=1\), \(z=y-1,y\) | \(C^1\) at \(y-2..y\), \(S^1\) at \(y-2..y+1\) | \(C^2=c'+O(\kappa_1)\) at \(y-2,y-1,y\) |
| 5 | (3.4), \(k=2\), \(z=y-1,y\) | \(S^2\) at \(y-1,y\), \(C^2\) at \(y-2,y-1,y\) | \(S^3=2cV_z+2c'+O(\kappa_1)\) |
| 6 | (3.5), \(k=2\), \(z=y\) | \(C^2\) at \(y-1,y\), \(S^2\) at \(y-1,y+1\) | \(C^3(y)=c''+O(\kappa_1)\) |
| 7 | (3.4), \(k=3\), \(z=y\) | \(S^3(y)\), \(C^3(y-1)\), \(C^3(y)\) | \(S^4(y)\) as stated |

**(3.9), with the error term in closed form.** Write \(s_j=S^0(y+j)\), \(\mathsf t_j=C^0(y+j)\), \(V_j=V_{y+j}\), \(P(E)=\prod_{i\le4}(E-E_i)=E^4-e_1E^3+e_2E^2-e_3E+e_4\). Computer algebra gives the exact identity

\[ 2cV_0^2+(2c'-2e_1c)V_0+(2c''-2e_1c'+2e_2c)=-\mathcal R, \]

\[ \begin{aligned}\mathcal R={}&-s_{-2}+s_2+P(V_0)\,s_0\\&-\bigl(3V_0^2+2V_0V_{-1}+V_{-1}^2-e_1(2V_0+V_{-1})+e_2+2\bigr)s_{-1}\\&+\bigl(3V_0^2+2V_0V_1+V_1^2-e_1(2V_0+V_1)+e_2+2\bigr)s_1\\&+(e_1-2V_0-2V_{-1})\,\mathsf t_{-2}+(-2V_0^3+e_1V_0^2-4V_0+e_1-e_3)\,\mathsf t_{-1}\\&+(4V_0^3-3e_1V_0^2+2e_2V_0+4V_0-e_1-e_3)\,\mathsf t_0+(2V_0+2V_1-e_1)\,\mathsf t_1 .\end{aligned} \]

All coefficients are bounded in terms of \(W\), so (3.9) follows at once. I confirmed the identity on 500 random rational instances. They include \(m=3\) with \(E_4=0\), also when \(E_4\) coincides with one of \(E_1,E_2,E_3\).

**Is \(E_4=0\) allowed to coincide with another \(E_i\)?** Yes. (3.9) uses only \(P(E_1)=\dots=P(E_m)=0\). (b2) uses only the first \(m\) equations, with the Vandermonde matrix of \(E_1,\dots,E_m\). So nothing is ever divided by \(E_4-E_i\).

**(b1), the measure estimate.**

* If \(M\) is the larger modulus of the two leading coefficients, then \(|c|\le\frac M2\) and \(|c'|\le\frac M2(1+|e_1|)\). So \(M\ge c_0\kappa_2\) with \(c_0=1/(4(W+3))\).
* Case \(|\alpha|\ge\mu/(4+4W)\): \(p=\alpha(V-r_1)(V-r_2)\), possibly with complex roots. Then \(\min_i|V-r_i|\le((4+4W)\varepsilon/\mu)^{1/2}\), and the measure is at most four times this number.
* Case \(|\alpha|<\mu/(4+4W)\), i.e. a small leading coefficient: then \(|\alpha'|\ge\mu\) and \(|p'|\ge\mu-2W|\alpha|\ge\frac\mu2\). The measure is at most \(4\varepsilon/\mu\le4(\varepsilon/\mu)^{1/2}\).
* If \(\varepsilon=C\kappa_1\) is larger than \(\mu=c_0\kappa_2\), the bound \(C\kappa_2\) is trivial with a larger \(C\).

**(b2).** If \(|c|,|c'|<\kappa_2\), then \(S^0,\dots,S^3=O(\kappa_2)\) at \(y-1\) and at \(y\). The rows of the inverse Vandermonde matrix are the coefficients of the Lagrange polynomials, hence bounded by \(C(g/2)^{-(m-1)}\). As \(|l_1|\ge1\) and \(g\le1\), (3.10) follows for \(m=3\) and \(m=4\).

### 3.4 Lemma 4, Step 3

* **Is the conditional law still uniform?** Yes. In Step 3 the point \(x_0\), the numbers \(E_i\) and the initial values are fixed and do not depend on \(V\). So \(V_{x+1}\) is independent of \(V_z\), \(z\le x\), and uniform. The exceptional sets are functions of the past only.
* **One group.** (3.8) for a group is contained in the union of five events "\(V_{x+1}\) lies in an interval of length \(C\kappa_2^2\)" and one event "\(V_y\) lies in a set of measure \(C\kappa_2\)", because (3.10) is impossible. Conditioning on \(V_z\), \(z\le x\) (or \(z\le y-1\)) and then on the past of the group gives \(5C\kappa_2^2+C\kappa_2\le C_5\kappa_2\).
* **Why (3.10) is impossible.** \(\psi_1(x-1)^2+\psi_1(x)^2\ge c/n\) holds because the inverse transfer matrices are bounded and \(|\psi_1(x_0)|\ge\frac12n^{-1/2}\). (3.10) would give at most \(C_4g^{-3}\kappa_2=C_4c_3/n\).
* **Number of groups.** \(420=70\cdot6\). The first group is \(x_0+2,\dots,x_0+7\) and uses \(\psi\) from \(x_0+1\) on. The last group ends at \(x_0+421\) and uses (3.3) up to \(x_0+420\).
* **Product.** A group depends on \(z\le y+1\), and the next group begins at \(y+3\). So the conditional probabilities multiply, and \((C_5\kappa_2)^{70}=C\kappa^{14}\).

### 3.5 Lemma 4, Step 4

* **\(x_0\), \(E_{\iota(i)}\), \(\varphi_{\iota(i)}\) depend on \(V\).** This is handled correctly by a union bound over deterministic data: at most \(n\) points \(x_0\), two directions, finitely many patterns, and at most \((C/\kappa)^{12}\) points of a fixed net. Only after this is Step 3 used, with fixed data.
* **The eigenvectors solve (3.3)** at \(x_0+1,\dots,x_0+420\), because these sites and their neighbours lie in \(B\).
* **Approximation.** The \(\psi_i\) depend on the \(3m\) numbers with a Lipschitz constant that depends only on \(W\). So \(|\psi_i-\varphi_{\iota(i)}|\le\kappa\) for large \(C_6\), and \(|S^0|\le\kappa+4\kappa(2+\kappa)\le13\kappa\).
* **No circularity.** The number \(13\) does not depend on \(C_6\). The order is \(W\to C_4,C_5\to c_3\to C_6\to C\).
* **The net point satisfies the conditions of Step 3**: \(|E_i-E_j|\ge g-2\kappa\ge\frac g2\) and \(|\psi_1(x_0)|\ge n^{-1/2}-\kappa\ge\frac12n^{-1/2}\). Both follow from \(\kappa=(c_3g^3/n)^5\) with small \(c_3\).
* **Reflection.** The reflected potential has the same law, and the direction is part of the union.
* **\(n\ge1000\).** The longer side of \(x_0\) has at least \(\lceil(n-1)/2\rceil\ge500\) sites. (\(n\ge842\) would be enough.)
* **\(14\) against \(12\).** \(n\cdot(C/\kappa)^{12}\cdot C\kappa^{14}=Cn\kappa^2\). For \(m=3\) the net has only \(9\) dimensions.

### 3.6 The remark after Lemma 4

The remark is correct (by hand, and symbolically for all \(v_1\ne v_2\)): \(S^0=0\) at even and at odd sites, \(E_1+E_2=v_1+v_2=E_3+E_4\), and moreover \(C^0=0\).

**The lemma is consistent with it.** In this example \(c=2\), and (3.9) reads \(4(V_y-v_1)(V_y-v_2)=0\). So \(V_y\) is always a root of the quadratic. This is alternative (b1), which confines \(V_y\) to a set of measure \(C\kappa_2\) and does not exclude anything for a single potential. The lemma claims only that a random potential stays in such sets with small probability. The example also shows that (3.9) must have degree two and that (b1) cannot be omitted.

### 3.7 Proposition 1

* **Cases.** \(|l|=2\) is \(E_a-E_b\). If \(|l|=4\) and \(\sum l_i=0\), the positive part has sum \(2\) and the negative part has sum \(-2\). So \(l\) has the components \((2,-2)\), or one of the patterns with \(m=3\), or one with \(m=4\). For \((2,-2)\) and \(|l|=2\) Lemma 3 gives \(Cn^2\eta\).
* **Number of pairs.** At most \(Cn^4\).
* **Excluded events.** \(Cn^2g+Cn\kappa^2\le Cn^2g\), because \(\kappa^2\le g\).
* **The intervals \(Q\).** Their number is at most \(C/(\kappa g)\), their length at most \(\kappa g/32\). It is enough that \(\mathsf g\ge g\) and \(|\partial_yf|>\kappa\) at one point of \(Q\). Since \(0\le\partial E_i/\partial V_y\le1\), every gap changes by at most \(\kappa g/32\), so \(\mathsf g\ge\frac g2\) on \(Q\).
* **Second derivative.** The formula is right (also checked numerically). It gives \(|\partial_y^2E_i|\le\frac4g\varphi_i(y)^2\le\frac4g\) and \(|\partial_y^2f|\le\frac{16}g\). So \(|\partial_yf|\) changes by at most \(\frac\kappa2\) on \(Q\) and has a fixed sign, and \(|f|\le\eta\) on a set of length at most \(4\eta/\kappa\).
* **Powers.** \(n^4\cdot n\cdot\frac1{\kappa g}\cdot\frac\eta\kappa\) with \(\kappa^{-2}=Cn^{10}g^{-30}\) is \(Cn^{15}g^{-31}\eta\). With \(g=\eta^{1/32}\) both terms are at most \(Cn^{15}\eta^{1/32}\). The choice of \(y\) depends on \(V\), which costs the factor \(n\).

### 3.8 Proposition 2

* **The event \(\mathcal N_t\).** \(B(x,r)\) has between \(r+1\ge1001\) and \(2r+1\) sites, so Proposition 1 applies. \(\varsigma_0/32=18\), and \(\sum_{x,r}r^{15}(w_xr)^{-18}<\infty\).
* **\(w_j\), \(t\) and the diameter.** \(tw_i\le\mathsf Q\) for \(i\in\operatorname{supp}l\), so \(w_{x_i}\le\mathsf Q^2\), \(tw_{x_i}\le\mathsf Q^3\) and \(|x_i-i|\le C\log\mathsf Q\). With \(r\le\mathsf Q^2\) this gives \(\eta(x_j,r)\ge\mathsf Q^{-5\varsigma_0}\ge\mathsf Q^{-6\varsigma_0}\).
* **\(r=2N\).** Then \(B(x_j,2N)=\Lambda\) and (3.12) is the claim itself.
* **\(r<2N\).** The residual of \(\varphi_i'\) sits at the two ends of \(B\) and has the values \(-\varphi_i(x_j\pm(r+1))\). At an end of \(\Lambda\) there is no residual. The distance from \(x_i\) to \(\Lambda\setminus B\) is at least \(\frac12K\log\mathsf Q\), so \(\epsilon=C\mathsf Q^{9-\gamma K/4}\).
* **Different eigenvectors go to different eigenvectors.** The eigenvalues of \(H_B\) have distances at least \(\eta\), by (3.12) with \(|l|=2\). So \(\varphi_i'\) has at least \(\frac9{10}\) of its mass on \(\psi_{k(i)}\). If \(k(i)=k(i')\), then \(|\langle\varphi_i',\varphi_{i'}'\rangle|\ge\frac9{10}-\frac1{100}\), but it is at most \(\epsilon^2\).
* **\(l\) with two or three components.** Since \(i\mapsto k(i)\) is injective, the vector \(\sum_il_ie_{k(i)}\) has the same components as \(l\). (3.12) covers all \(l\) with \(|l|\in\{2,4\}\), including \((2,-2)\) and \(m=3\).
* **Conclusion.** \(|l\cdot\lambda|\ge\eta-4\cdot2\epsilon\ge\frac12\eta\ge\mathsf Q^{-8\varsigma_0}\).
* **\(K_0\) is absolute.** \(K_0=8\cdot576=4608\), and the exponents \(24\) and \(3\) of (2.5) are smaller. \(W\) enters only in \(\gamma\), \(K\), \(t_1\) and \(C_H\). The probability is at least \(1-C/t-Ct^{-18}\), so \(c_H=1\). For \(t<t_1\) the claim is empty, because \(C_H\ge t_1\).
* **\(N<1000\)** is not claimed: \(N_0=1000\), and (H) asks only for \(N\ge N_0\).

## 4. Second derivation of Lemma 4

This replaces Steps 1 and 2. It uses polynomials in \(E\) instead of the numbers \(S^k,C^k\) with \(k\ge1\), and it needs no Vandermonde matrix.

**Setting.** \(E_1,\dots,E_m\in[-3,W+3]\), and for \(m=3\) an auxiliary number \(E_4=W+4\), without a function \(\psi_4\). Let \(P=\prod_{i\le4}(E-E_i)\), \(P_i=P/(E-E_i)\), and

\[ F_x(E)=\sum_{i\le m}l_i\psi_i(x)^2P_i(E),\qquad G_x(E)=\sum_{i\le m}l_i\psi_i(x)\psi_i(x+1)P_i(E). \]

These polynomials have degree at most \(3\), and their coefficients of \(E^3\) are \(S^0(x)\) and \(C^0(x)\). From \((E-V_x)P_i=P+(E_i-V_x)P_i\) and (3.3) we get two exact identities:

\[ (E-V_x)F_x=G_x+G_{x-1}+S^0(x)P, \tag{A}\]
\[ (E-V_x)(G_{x-1}-G_x)=F_{x-1}-F_{x+1}+\bigl(C^0(x-1)-C^0(x)\bigr)P . \tag{B}\]

*Division.* If \((E-V)Q=R\) with \(|V|\le W\), then \(q_{k-1}=r_k+Vq_k\). So the coefficients of \(Q\) are bounded by \(C\max_{k\ge1}|r_k|\), and \(r_0\) is not needed.

**One group.** Assume (3.8) and \(C^0(z)=O(\kappa_1)\) for \(z=y-3,\dots,y+1\); this is what (a) leaves. \(Q\equiv Q'\) means that all coefficients agree up to \(O(\kappa_1)\), and \([E^k]\) denotes a coefficient.

1. The coefficient of \(E^3\) in (A) at \(x=y-2,\dots,y+1\) gives \([E^2]F_x=O(\kappa_1)\).
2. The coefficient of \(E^3\) in (B) at the same sites gives \([E^2]G_z=\gamma+O(\kappa_1)\) for \(z=y-3,\dots,y+1\), with \(\gamma:=[E^2]G_{y-1}\). Then the coefficient of \(E^2\) in (A) gives \([E]F_x=2\gamma+O(\kappa_1)\) for \(x=y-2,\dots,y+1\).
3. So for \(x=y-1\) and \(x=y\) all coefficients with \(k\ge1\) on the right side of (B) are \(O(\kappa_1)\). By division \(G_{y-2}\equiv G_{y-1}\equiv G_y\). Put \(\Gamma=G_{y-1}\equiv\gamma E^2+\gamma'E+\gamma''\). It depends only on \(V_z\), \(z\le y-1\).
4. Now (A) reads \((E-V_x)F_x\equiv2\Gamma\) for \(x=y-1,y\). At \(E=V_y\) it gives

\[ |\gamma V_y^2+\gamma'V_y+\gamma''|\le C\kappa_1, \]

and division gives \(F_x\equiv2\gamma E+2(\gamma'+\gamma V_x)\) for \(x=y-1,y\).

5. If \(\max(|\gamma|,|\gamma'|)\ge\kappa_2\), then \(V_y\) lies in a set of measure at most \(C\kappa_2\), by the estimate for quadratic polynomials in (b1). This set is determined by \(V_z\), \(z\le y-1\). Otherwise \(F_{y-1}\) and \(F_y\) have coefficients \(O(\kappa_2)\). At \(E=E_1\) only one term survives: \(F_x(E_1)=l_1\psi_1(x)^2P_1(E_1)\), with \(|P_1(E_1)|\ge(g/2)^3\). (For \(m=3\) use \(|E_1-E_4|\ge1\).) So \(\psi_1(y-1)^2+\psi_1(y)^2\le Cg^{-3}\kappa_2\), which is (3.10).

The conditional probability of the group is therefore at most \(5C\kappa_2^2+C\kappa_2\) again, and Steps 3 and 4 of the text finish the proof.

**Relation with the text.** With the same \(E_4\) in both derivations, the exact relation is \(2G_{y-1}(V_y)=\) [left side of (3.9)] \(+\,2C^0(y-1)\bigl(V_y^3-e_1V_y^2+e_2V_y-e_3\bigr)\). (A), (B) and this relation were checked exactly on 700 random rational instances. The two derivations confirm each other. Here \(E_4\) must stay away from \(E_1\), because step 5 divides by \(P_1(E_1)\). In the text this is not necessary.

## 5. The exact solutions behind the remark

This is not needed for the proof, but it shows what Lemma 4 has to overcome. Suppose that \(S^0=C^0=0\) on a long interval, the \(E_i\) are distinct and no \(\psi_i\) vanishes identically. Then Section 4 holds without errors, and since only one term survives at \(E=E_i\),

\[ \Gamma(E_i)^2=F_x(E_i)F_{x+1}(E_i)\qquad(i\le m). \]

* If \(\gamma\ne0\), then \(\Gamma=\gamma(E-r_1)(E-r_2)\), every \(V_x\) is \(r_1\) or \(r_2\), and \(F_x=2\gamma(E-\bar r_x)\) with the other root \(\bar r_x\).
* If \(V_x\ne V_{x+1}\), the \(E_i\) are zeros of \((E-r_1)(E-r_2)\bigl((E-r_1)(E-r_2)-4\bigr)\). These are exactly the four energies of the remark.
* If \(V_x=V_{x+1}=r_1\), the \(E_i\) are zeros of \((E-r_2)^2\bigl((E-r_1)^2-4\bigr)\), so there are at most three. If \(\gamma=0\), there are at most two.
* So for \(m=4\) the potential must alternate, and the remark describes the only solutions, up to a common factor, signs and a translation. For \(m=3\) there are none, because \(F_x(E_4)=0\) forces \(\bar r_x=E_4\) for all \(x\), so \(V\) is constant and only two energies are left.

**A second kind of example, with \(C^0\ne0\).** Let \(V\equiv v\) on the whole box. Then \(\varphi_{n+1-k}(x)^2=\varphi_k(x)^2\), so the gradient of \(f=E_a+E_b-E_{n+1-a}-E_{n+1-b}\) vanishes at every site for the true eigenvectors, although \(f\ne0\). The set of potentials in Lemma 4 is therefore not empty. In this example alternative (a) confines \(V\). It is again consistent with the lemma, which is a statement about probability.

## 6. Attempts to break the statements

All numbers in this section are evidence and not proof. The programs and their output are in `checks/fixed-hopping-audit-a`.

### 6.1 Exact checks

These use rational arithmetic or computer algebra.

* The Jacobian of Lemma 1 for \(n=2,\dots,6\).
* (3.4) to (3.7) on 6400 random instances, together with the statements about the dependence on \(V_z\).
* The leading terms in the seven bullet points of Step 2 (b), symbolically. The closed formula for \(\mathcal R\) in (3.9), on 500 random instances.
* The identities (A) and (B) of Section 4 and their relation with (3.9), on 700 random instances.
* The remark after Lemma 4, symbolically for all \(v_1\ne v_2\).

### 6.2 Numerical tests

| Statement | Test | Result |
|---|---|---|
| Lemma 1, change of variables | Both sides by Monte Carlo in 8 cases, \(n=2,\dots,5\), \(W=0.3\) to \(6\) | Agreement within the statistical error, for example 0.3608(3) and 0.3604(4) for \(n=5\), \(W=6\), \((x,y)=(1,5)\) |
| Lemma 1, contraction | Largest norm of the discretised \(T_1^2\) over \(\lambda\) for \(W=0.25,\,1,\,4,\,20\) | 0.9991, 0.9903, 0.8730, 0.4403. The proved bound \((1-\delta)^{1/2}\) is larger in every case |
| (2.3) | \(n=120\), \(W=2,4,8\), distances \(1\) to \(80\), 400 potentials | The left side is below the right side at all distances |
| Lemma 2 | \(N=300,1000\), \(W=2,4,8\), \(t=3\) | (2.6), (2.9), the labels and the decay hold in all runs. The bound for the fourth moment fails for \(t=3\) in one run (\(W=2\), \(N=300\)). For \(N=1000\) and 6 potentials the smallest admissible \(t\) is 5.5 for \(W=1\) and 3.9 for \(W=2\). This is the constant \(t_0(W)\) |
| Lemma 3 | \(W=0.2,1,4\), \(n=3,10,50\), \(\lvert I\rvert=0.02,0.2,1\) | The largest ratio of the two sides is 0.99 for the first and 0.49 for the second estimate. No violation of the interlacing in 20000 random cases |
| Lemma 4, Step 2 | Search for the worst initial values: maximise the conditional probability \(p(\kappa)\) of (3.8) for one group over the energies (with distances of at least \(\frac12\)) and over the values at the sites \(y-4,y-3\), for \(W=0.05\) to \(4\). Starting points: random values, the example of the remark, and solutions for constant potentials | The largest value found at \(\kappa=10^{-3}\) is \(1.2\cdot10^{-5}\) (\(W=0.05\)), while \(\kappa^{1/5}=0.25\). Between \(\kappa=10^{-3}\) and \(10^{-5}\) the largest value found decreases faster than \(\kappa^{3}\). The proof needs only \(C\kappa^{1/5}\) |
| Lemma 4 | Minimum of \(\max_y\lvert\partial f/\partial V_y\rvert\) over all patterns and all index sets, \(W=0.05\) to \(8\) | \(n=100\), 400 potentials for each \(W\): at least \(1.5\cdot10^{-3}\). \(n=1000\), 3 potentials for each \(W\): at least \(8\cdot10^{-4}\). The smallest values belong to \(W=0.05\). No relation with small gaps was visible |
| Proposition 1 | \(\lvert l\rvert=4\) with \(m=3,4\); \(n=100,200,400\) with 20000, 6000, 1500 potentials; \(W=0.05,1,4\) | \(\mathbb P(\min\lvert l\cdot E\rvert\le\eta)\) is about \((0.07\text{ to }0.22)\,n^4\eta/(W+4)\), linear in \(\eta\). This is much smaller than \(n^{15}\eta^{1/32}\) |
| Proposition 1, second derivative | Finite differences, \(n=30\), \(W=2\) | Error \(4\cdot10^{-7}\) for values up to \(0.56\) |
| Proposition 2 | \(N=1000\), \(W=2,4,8\), 1500 random supports for each \(W\) | The map \(i\mapsto k(i)\) was injective in all cases. The largest \(\lvert E_{k(i)}-\lambda_i\rvert\) was \(1.1\cdot10^{-3}\), \(5.3\cdot10^{-4}\), \(2.3\cdot10^{-8}\), with boxes of radius \(\operatorname{diam}\operatorname{supp}l\) plus 150, 60, 40 |
| Constant potential (Section 5) | \(n=50,101,200\) | The gradient of \(E_a+E_b-E_{n+1-a}-E_{n+1-b}\) is \(0\) up to \(3\cdot10^{-16}\), while all gaps are at least \(7\cdot10^{-4}\). After a random perturbation of size \(\varepsilon\) the smallest gradient is about \(0.05\varepsilon\) to \(0.13\varepsilon\) |

None of these attempts gave a counterexample or a contradiction to an estimate of the text.

## 7. General points

* **Order of the constants.** No constant is used before it can be chosen. Lemma 4: \(W\to C_4,C_5\to c_3\to C_6\to C\). Proposition 2: \(W\to\gamma,t_0\to K\to t_1\to C_H\). For Lemma 4 I also computed admissible explicit values for \(W=0.1,1,4,20\) in this order; for \(W=1\) they are \(C_5\approx1.5\cdot10^6\), \(C_4\approx9.4\cdot10^5\), \(c_3\approx10^{-535}\). So \(c_3\) is extremely small, but it depends only on \(W\).
* **Hidden dependence.** None. All constants are uniform in \(n,x,y,N,t,g,\eta\) and in \(\iota\). \(K_0\) and \(N_0\) are absolute.
* **Sentences stronger than the proof.** None in Sections 2 and 3.
* **Unstated genericity.** None. The eigenvalues are simple for every \(V\). The potentials with a zero of an eigenvector are treated as a null set in Lemma 1 and play no role later.
* **Quoted theorems.** Sections 2 and 3 use no theorem from [A], [B] or [D], and no external theorem beyond textbook facts (change of variables, rank-one interlacing, second-order perturbation theory). Their proofs are complete in the text.

## 8. Optional changes of wording

None of these is an error.

| Place | Remark | Suggested text |
|---|---|---|
| 3.2, (3.8) and (3.11) | \(c_3\) depends on the constant in (3.8), but its value \(13\) is given only in Step 4 | Write \(13\kappa\) instead of \(C\kappa\) in (3.8) and (3.11) |
| 3.2, Step 2 | The assumption "\(\lvert\psi_i\rvert\le C\) at the sites \(y-4,\dots,y+2\)" is never used in Step 2 | Delete it, or leave it |
| 3.2, idea of the proof | "we obtain independent factors": the events of different groups are not independent | "for different groups the conditional probabilities can be multiplied" |
| 3.4 | \(t_1\) is named before \(K\), but \(t_1\) depends on \(K\) | "Let \(K\) be a large number which depends only on \(W\); it is chosen before \(t_1\)" |
| 3.4, (3.12) | \(l\in\mathbb Z^{B(x,r)}\) presupposes a numbering of the eigenvalues of \(H_{B(x,r)}\) by the sites | "where the eigenvalues of \(H_{B(x,r)}\) are numbered by the sites of \(B(x,r)\) in an arbitrary way" |

## 9. Sources that were compared

I read the following texts at the places named. The statements of the note about them that concern Sections 2 and 3 are correct.

* J.-M. Combes, F. Germinet, A. Klein, arXiv:0804.3202v3 (19 March 2009), Theorem 2.1. Its second inequality with \(I_1=I_2=I\) is the second estimate of Lemma 3.
* D. Damanik, arXiv:1107.1094v1 (6 July 2011), Section 4.1. The change of variables is (38), the determinant is (39), and the estimate is part of the proof of Theorem 4.1, for symmetric intervals.
* W. Liu, W.-M. Wang, arXiv:2201.00173v1 (1 January 2022), Section 3 and Appendix A: labels in the order of the localisation centres.
* S. Fishman, Y. Krivolapov, A. Soffer, arXiv:0809.0121v1 (31 August 2008), Theorem 7. The dependence of the bound on \(\delta\) is not given there. The review arXiv:1108.2956v1 (15 August 2011) says on p. 16 that a control of linear combinations of more than two eigenvalues is needed, and names such denominators in item (iv) of its list of open problems (Section 5.1).
* M. Aizenman, S. Warzel, arXiv:0804.4231v2 (4 November 2008), Theorem 3.1 and the paragraph after it (p. 5): eigenvalues with overlapping eigenfunctions are not covered.
* W. De Roeck, F. Huveneers, O. A. Prośniak, arXiv:2308.11243v2 (2 January 2025), Theorem 5 and Section 5. Their denominators contain the square roots \(\nu_k\) of the eigenvalues, and they say on p. 4 that the approach would not have worked for the nonlinear Schrödinger equation.
* F. Klopp, arXiv:1004.1261v2 (5 September 2010), Lemma 2.4 (2): in dimension one, for two eigenvalues near two fixed different energies, the gradients are different with large probability.

So the sentence at the beginning of Section 3, that the needed estimate is not contained in the papers named there, is right. I did not search for other literature.

## 10. What was not checked

* Sections 0, 1 and 4 to 12 were read, but not audited, except for the definition of (H) and the sources in Section 9. While reading I looked at the places where Sections 2 and 3 are used. These are the definition of good potentials in Section 4.2, the divisors in Lemma 7, and Lemma 16. They need the three estimates in (1.9) for \(|l|\in\{2,4\}\) and \(\sum_il_i=0\), and Proposition 2 proves exactly these.
* Whether Lemma 4 and Proposition 1 are new.
