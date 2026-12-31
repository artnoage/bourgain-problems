# Exact (symbolic) check of every exponent identity used in Sections 3.1, 3.2.1-3.2.3 of arXiv:2612.48329v1.
import sympy as sp
a,A,q,d,al,h,v,eta0,eta,J,n1,n2,Cp=sp.symbols('a A q d alpha h v eta0 eta J nu1 nu2 Cprime',positive=True)
Z=lambda e: sp.simplify(e)==0
ok=[]
def chk(name,e): ok.append((name,Z(e)))
th=a*(A-a)/(2*A*(a-1)); be=(a-1)/(A-1); c=(a-1)/(a*(3-a))
# (12),(13)
chk('(12) exponents sum to one', a/(2*A)+(sp.Rational(1,2)-th/a)+th-1)
chk('(13) power of |V|', 2*a*(sp.Rational(1,2)-th/a)+2*th-a)
chk('(13) power of T_U', -(A-a)*a/(2*A)+(a-1)*th)
# (11): V_i=(T^{A-a}W^{a-q})^{1/(A-q)} is a geometric mean
chk('(11) geometric mean', (A-a)/(A-q)+(a-q)/(A-q)-1)
# (10)
chk('(10) Hoelder exponents', 1/a+(a-q)/a+(q-1)/a-1)
# Lemma 2.1 with lower exponent u=(1+a)/2
u=(1+a)/2; t=(1/u-1/a)/(1/u-sp.Rational(1,2))
chk('Lemma 2.1: a*t/2=(a-u)/(2-u)', a*t/2-(a-u)/(2-u))
chk('(28): (a-u)/(2-u)=a*c', (a-u)/(2-u)-a*c)
# Lemma 3.2: total power of K(M) and gain
chk('Lemma 3.2: power of K(M)', a/(2*A)+(sp.Rational(1,2)-th/a)+th*1-1)
chk('Lemma 3.2: gain in the mixed integral', (al*eta0/2)*(1/a)*th-al*eta0*th/(2*a))
# gap case
chk('beta: power of |F_j|', 2*A*be+2*(1-be)-2*a)
chk('beta: power of T_j', -(A-a)*be+(a-1)*(1-be))
chk('sum over j: Hoelder', be/a+(1-be)+be*(a-1)/a-1)
chk('sum over j: power of m_j', (1-a)*be/a+be*(a-1)/a)
chk('K-power: alpha h + alpha(1-v-h) - alpha(1-v)', al*h+al*(1-v-h)-al*(1-v))
chk('Omega^{ac} with Omega=M^{-alpha h/a}', (al*h/a)*(a*c)-al*h*c)
# interpolation 1/u=beta*/2+(1-beta*)/(2a), u=2ad/(d+1), beta*=1/(d(a-1))
bs=1/(d*(a-1)); uu=2*a*d/(d+1)
chk('beta_*: interpolation', 1/uu-bs/2-(1-bs)/(2*a))
# k_J=(3*2^J+1)D from k_0=4D, k_{i+1}=2k_i-D
D=sp.symbols('D',positive=True); k=4*D; good=True
for j in range(1,12):
    k=sp.expand(2*k-D); good&=sp.simplify(k-(3*2**j+1)*D)==0
ok.append(('k_J=(3*2^J+1)D for J<=11',good))
for nme,b in ok: print('OK ' if b else 'BAD',nme)
# positivity / ranges on a grid of admissible exponents (exact rationals)
R=sp.Rational; bad=0; cnt=0
for dd in range(2,9):
    hi=min(R(2),1+R(2,dd))
    for i in range(1,20):
        aa=1+(hi-1)*R(i,20)
        Amax=min(R(2),1+R(2,dd),aa/(2-aa))
        for jj in range(1,10):
            AA=aa+(Amax-aa)*R(jj,10); cnt+=1
            thv=aa*(AA-aa)/(2*AA*(aa-1)); bv=(aa-1)/(AA-1); cv=(aa-1)/(aa*(3-aa)); bsv=min(R(1),1/(dd*(aa-1)))
            if not(0<thv and R(1,2)-thv/aa>0 and 0<bv<1 and 0<cv<R(1,2) and 2*bsv>1 and AA<1+R(2,dd-1) and 1<(1+aa)/2<aa): bad+=1
print('ranges (theta, 1/2-theta/a, beta, c, 2beta_*>1, A admissible in dimension d-1): cases',cnt,'bad',bad)
print('at a=1+2/d: 2*beta_* =',[2*min(R(1),1/(dd*R(2,dd))) for dd in range(2,9)],' (no gain: the deduction of Lemma 3.3 stops exactly here)')
