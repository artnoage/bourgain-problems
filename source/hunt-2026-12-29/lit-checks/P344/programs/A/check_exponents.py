# Exact (symbolic) check of all exponent identities used in Section 2 of arXiv:2612.48329v1.
from sympy import symbols, simplify, Rational as R
a,q,A,u,r,d,K,L=symbols('a q A u r d K L',positive=True)
ok=lambda name,e: print(f"{name:66s}", "OK" if simplify(e)==0 else f"FAIL {simplify(e)}")
th=a*(A-a)/(2*A*(a-1))                       # vartheta of (12)
ok("(10) Hoelder: 1/a+(q-1)/a+(a-q)/a = 1", 1/a+(q-1)/a+(a-q)/a-1)
ok("(11) Hoelder: (A-a)/(A-q)+(a-q)/(A-q) = 1", (A-a)/(A-q)+(a-q)/(A-q)-1)
ok("(12) the three numbers add up to 1", a/(2*A)+(R(1,2)-th/a)+th-1)
ok("(13) power of |U|", 2*A*a/(2*A)-a)
ok("(13) power of |V|", 2*a*(R(1,2)-th/a)+2*th-a)
ok("(13) power of T_U", -(A-a)*a/(2*A)+(a-1)*th)
ok("(12) second number = 0 exactly at A = a/(2-a)", (R(1,2)-th/a).subs(A,a/(2-a)))
t=2*(a-u)/(a*(2-u))
ok("L2.1 interpolation 1/a = (1-t)/u + t/2", (1-t)/u+t/2-1/a)
ok("L2.1 power of eta: a t/2 = (a-u)/(2-u)", a*t/2-(a-u)/(2-u))
ok("2.2.1 V_i^{2-q}: (2-a)+(a-q) = 2-q", (2-a)+(a-q)-(2-q))
ok("2.2.1 HLS exponent 2/(2-(2-q)) = 2/q", 2/(2-(2-q))-2/q)
ok("2.2.1 int g^{2/q}: T-power (2-(2-a))/q = a/q", (2-(2-a))/q-a/q)
ok("2.2.1 int g^{2/q}: V-power 1-2/q = -(2-q)/q", 1-2/q+(2-q)/q)
ok("2.2.1 |F|: 4(a-1)+2(2-a) = 2a", 4*(a-1)+2*(2-a)-2*a)
ok("2.2.1 T: -(2-a)(a-1)+(a-1)(2-a) = 0", -(2-a)*(a-1)+(a-1)*(2-a))
g=(q-1)/(r-1)
ok("L2.4 r g + 1 - g = q", r*g+1-g-q)
ok("L2.4 first Hoelder: (r g + (1-g) + (a-q))/a = 1", (r*g+(1-g)+(a-q))/a-1)
ok("L2.4 second Hoelder: g + r (1-g)/r = 1", g+r*(1-g)/r-1)
ok("(20) homogeneity: 1 - a + (a-q) + q = 1", 1-a+(a-q)+q-1)
s=2*(a-1)/a
ok("(22) power of T_U: a s/2 = a-1", a*s/2-(a-1))
ok("(22) power of T_V: a s/2 + a(1-s) = 1", a*s/2+a*(1-s)-1)
ok("(22) power of 1/kappa_0", a*(q-1)/2*s-(a-1)*(q-1))
ok("(22) power of K", (2-q)*s+(1-s)-(1-2*(a-1)*(q-1)/a))
ok("L2.5 final power of K", a/(2*A)+R(1,2)-th/a+th*(1-2*(a-1)*(q-1)/a)-(1-2*th*(a-1)*(q-1)/a))
ok("(17) focusing example: exponent zero at a=1+3/d", (d*a-d-3).subs(a,1+3/d))
# sign conditions on a grid with exact rationals
bad=0;cnt=0
for dd in range(2,9):
    top=min(R(2),1+R(2,dd))
    for i in range(1,40):
        aa=1+(top-1)*R(i,40); Amax=min(R(2),1+R(2,dd),aa/(2-aa))
        assert Amax>aa
        for k in range(1,10):
            AA=aa+(Amax-aa)*R(k,10); tt=aa*(AA-aa)/(2*AA*(aa-1))
            cnt+=1
            if not (tt>0 and R(1,2)-tt/aa>0 and AA<1+R(2,dd-1) and AA<2): bad+=1
print("sign conditions of (12) and A<1+2/(d-1):",cnt,"cases,",bad,"failures")
print("at a=1+2/d the admissible interval a<A<min(2,1+2/d,...) is empty: yes, since min(...)<=1+2/d=a")
