"""Exact symbolic check of the exponents used in arXiv:2612.48329v1
(Sections 2, 3.2-3.4 and 4).  Every assertion is an identity of rational functions."""
import sympy as sp
a,q,A,d,eta,alpha,K,x,H,J,r=sp.symbols('a q A d eta alpha K x H J r',positive=True)
def zero(e,name):
    s=sp.simplify(sp.together(sp.expand(e)))
    assert s==0,(name,s)
    print('ok ',name)
th=a*(A-a)/(2*A*(a-1))                 # vartheta in (12)
be=(a-1)/(A-1)                         # beta in the gap case and (35)

# (10): Hoelder exponents 1/a + (q-1)/a + (a-q)/a = 1
zero(1/a+(q-1)/a+(a-q)/a-1,'(10) sum of Hoelder exponents')
# (11): V=(T^(A-a) W^(a-q))^(1/(A-q))
zero((A-a)/(A-q)+(a-q)/(A-q)-1,'(11) exponents of the new weight')
# (13)
zero(a/(2*A)+(sp.Rational(1,2)-th/a)+th-1,'(13) exponents sum to one')
zero(2*A*a/(2*A)-a,'(13) power of U')
zero(2*a*(sp.Rational(1,2)-th/a)+2*th-a,'(13) power of V')
zero(-(A-a)*a/(2*A)+(a-1)*th,'(13) power of T_U')
# 1/2-theta/a>0  <=>  A<a/(2-a)
zero((sp.Rational(1,2)-th/a)-(a-A*(2-a))/(2*A*(a-1)),'(13) positivity <=> A<a/(2-a)')
# (14)
zero((2*a-2)*a/(a-1)-2*a,'(14) dual exponent')
# Lemma 2.1: interpolation between L^u and L^2
u=sp.symbols('u',positive=True)
t=(1/u-1/a)/(1/u-sp.Rational(1,2))
zero(t/2*a-(a-u)/(2-u),'Lemma 2.1 exponent of eta')
zero(((a-u)/(2-u)).subs(u,(1+a)/2)-(a-1)/(3-a),'exponent at u=(1+a)/2')
# d=1: weight, HLS, interpolation
zero((2-a)/(2-q)+(a-q)/(2-q)-1,'d=1 weight V')
p=2/(2-(2-q))
zero(p-2/q,'d=1 HLS exponent 2N/(2N-lambda), N=1, lambda=2-q')
zero((2/q)-(2-a)/q-a/q,'d=1 power of T_i after HLS')
zero(4*(a-1)+2*(2-a)-2*a,'d=1 interpolation: power of F')
zero(-(2-a)*(a-1)+(a-1)*(2-a),'d=1 interpolation: power of T')
# (19)
rr=sp.symbols('rr',positive=True); g=(q-1)/(rr-1)
zero(rr*g+1-g-q,'(19) r gamma+1-gamma=q')
# (22)
lam=2*(a-1)/a
zero((2-q)*lam+(1-lam)-(1-2*(a-1)*(q-1)/a),'(22) power of K')
zero(-(a*(q-1)/2)*lam+(a-1)*(q-1),'(22) power of kappa_0')
zero(a/2*lam-(a-1),'(22) power of T_U')
zero(a/2*lam+a*(1-lam)-1,'(22) power of T_V')
# Lemma 2.5 and Section 4: K^(1-theta*2(a-1)(q-1)/a)
zero(a/(2*A)+(sp.Rational(1,2)-th/a)+th*(1-2*(a-1)*(q-1)/a)-(1-th*2*(a-1)*(q-1)/a),'power of K in (21)')
# gap case
zero(2*A*be+2*(1-be)-2*a,'gap: power of F_j'); zero(-(A-a)*be+(a-1)*(1-be),'gap: power of T_j')
zero(be/a+(1-be)+be*(a-1)/a-1,'gap: Hoelder over the groups')
# Prop 3.4: k_J=(3*2^J+1)D
D=sp.symbols('D',positive=True); k=4*D
for i in range(1,12):
    k=2*k-D; zero(k-(3*2**i+1)*D,'k_%d'%i)
# u, beta_*
bs=1/(d*(a-1)); uu=2*a*d/(d+1)
zero(1/uu-(bs/2+(1-bs)/(2*a)),'1/u=beta_*/2+(1-beta_*)/(2a) for u>2')
zero(2*a/((d+1)*uu)-1/d,'2a/((d+1)u)=1/d')
zero((2*bs).subs(a,1+2/d)-1,'2 beta_*=1 at a=1+2/d')
# (19) with r=d+1, q=a
zero(((a-1)/d)-((q-1)/(rr-1)).subs({q:a,rr:d+1}),'gamma=(a-1)/d')
# (32)
zero(-(A-a)*a/A+a*(1-a/A),'(32) power of T_j')
# (35)
zero(A*be+(1-be)-a,'(35) power of U'); zero(-(A-a)*be/2+(a-1)/2*(1-be),'(35) power of T_U')
zero(be+(2-q)*(1-be)-1+(q-1)*(1-be),'(35)+(20): power of K')
# Section 3.4
zero(1/(2*a)+(q-1)/(2*a)+(a-q)/(2*a)+sp.Rational(1,2)-1,'(36) Hoelder exponents')
zero((a-q)/a+(q-a-1)+1-(q-a)*(1-1/a),'(36) integrated: power of W_V')
zero(a/(2*A)+(sp.Rational(1,2)-th/a)+th*(1-1/a)-(1-th/a),'mixed estimate: power of J_k')
zero((a-1)-a*(1-1/a),'power of T_V')
# Section 4
zero((q-1)/(a-1)+(a-q)/(a-1)-1,'pi_D: exponents')
zero((1-a)*(q-1)/(a-1)-(1-q),'pi_D^(1-a): power of m_D')
zero((1-a)*(a-q)/(a-1)-(q-a),'pi_D^(1-a): power of W_D/W_U')
zero((q-1)/(a-1)*(a-1)/(3-a)-(q-1)/(3-a),'(38): power of sigma')
de=(q-1)*(A-a)/(2*A); ep=(q-1)*(A-a)/(2*d*a*(3-a))
zero(2*(a-1)*(q-1)/a*th-2*de,'2(a-1)(q-1)theta/a=2 delta')
zero(d*2*(3-a)*a*ep/(2*A)-de,'M^(a eps/(2A)) = base^delta')
zero(2*(3-a)*(q-1)*(a-1)/(a*(3-a))-2*(a-1)*(q-1)/a,'balance of the two terms')
zero(a/2*2*(a-1)*(q-1)/a-(a-1)*(q-1),'kappa_0 in (22) = kappa_0^(a/2) per K')
# case s/s_* <= C kappa_0^-2 : (kappa^-2d)^eps with eps=a delta/(2d)
dl=sp.symbols('dl',positive=True)
zero(2*d*(a*dl/(2*d))-a*dl,'case of few caps')
# convergence at infinity of the integral in u: exponent (a-q)/a+(q-a-1) < -1
e=sp.simplify((a-q)/a+(q-a-1)+1); zero(e+(a-q)*(a-1)/a,'exponent+1 = -(a-q)(a-1)/a <0')
# gap case, last lines: c=(a-1)/(a(3-a)); Omega^(ac) with Omega=M^(-alpha h/a) gives M^(-alpha h c)
h,v=sp.symbols('h v',positive=True); c=(a-1)/(a*(3-a))
zero(a*c-(a-1)/(3-a),'gap: exponent of Omega in (28)')
zero(-(alpha*h/a)*a*c+alpha*h*c,'gap: last power of M')
zero(alpha*h+be*alpha*(1-v-h)-alpha*(1-v)+(1-be)*alpha*(1-v-h),'gap: division by K_*')
# scaling of (22) and of Proposition 4.1: (f,W) -> (rho^(1/2) f, rho W)
zero((a-1)+1-(a-q)-q,'(22): homogeneous of degree q')
zero(a-(a-q)-q,'Proposition 4.1: homogeneous of degree q')
# Lemma 3.2: total power of K(M), and the gain
zero(a/(2*A)+th+sp.Rational(1,2)-th/a-1,'Lemma 3.2: power of K(M)')
print('ALL EXPONENTS OK')
