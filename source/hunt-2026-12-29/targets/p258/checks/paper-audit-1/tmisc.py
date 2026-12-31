import random, math, cmath
from mpmath import mp, mpf, matrix, inverse, quad, pi, log, sqrt, mpc, exp, cos, sin
mp.dps=40; random.seed(5)
# (i) (4.4), (4.5), (4.7) for a random potential and random real solution
worst=0
for _ in range(200):
    k=mpf(random.uniform(0.05,3.09)); V=[0]+[mpf(random.uniform(-3,3)) for _ in range(12)]
    p=[mpf(random.gauss(0,1)),mpf(random.gauss(0,1))]
    for n in range(1,13): p.append((2*cos(k)-V[n])*p[n]-p[n-1])
    z=[p[n+1]-mp.expj(-k)*p[n] for n in range(13)]
    for n in range(1,13):
        w=mp.expj(k)*z[n-1]; w=w-V[n]/sin(k)*w.imag; worst=max(worst,abs(w-z[n])/abs(z[n]))
        r=abs(z[n])/sqrt(p[n]**2+p[n+1]**2); assert sqrt(1-abs(cos(k)))-mpf(10)**-30<=r<=sqrt(2)
print("(4.4): max relative error",mp.nstr(worst,3),"; (4.5) holds")
# (ii) mean of |U_v|^-2 is 1; Phi(v)<1 ; closed form Phi(v)
def f(v,t): return 1/((cos(t)-v*sin(t))**2+sin(t)**2)
for v in (0.01,0.3,1,3,20):
    a=quad(lambda t:f(mpf(v),t),mp.linspace(0,2*pi,9))/(2*pi); b=quad(lambda t:sqrt(f(mpf(v),t)),mp.linspace(0,2*pi,9))/(2*pi)
    print("v=",v," mean |U|^-2 =",mp.nstr(a,12)," Phi =",mp.nstr(b,12))
# (iii) second derivation A: |G(a,b)| = |psi_a|/R_b and Im G(a,a) = -|G(a,b)|^2 for J with V(b)+i
w1=w2=0
for _ in range(60):
    b=random.randint(1,8); V=[mpf(random.uniform(-2,2)) for _ in range(b)]; E=mpf(random.uniform(-4,4))
    J=matrix(b,b)
    for i in range(b):
        J[i,i]=V[i]-E
        if i+1<b: J[i,i+1]=J[i+1,i]=1
    J[b-1,b-1]+=mpc(0,1); G=inverse(J)
    p=[mpf(0),mpf(1)]
    for n in range(1,b+1): p.append((E-V[n-1])*p[n]-p[n-1])
    for a in range(1,b+1):
        w1=max(w1,abs(abs(G[a-1,b-1])**2-p[a]**2/(p[b]**2+p[b+1]**2))); w2=max(w2,abs(G[a-1,a-1].imag+abs(G[a-1,b-1])**2))
print("dissipative matrix: errors",mp.nstr(w1,3),mp.nstr(w2,3))
# (iv) Lemma 3.4: (3.7), (3.8) and the size of the decaying solution for V in {0,1} random, E=0.3
mp.dps=400
N=1500; V=[0]+[random.randint(0,1) for _ in range(N+1)]; E=mpf('0.3'); M=1+E+1
w=[(mpf(1),mpf(0))]; z=[(mpf(0),mpf(1))]      # vectors (psi(n+1),psi(n)); w_0=(1,0), w_0^perp=(0,1)
for n in range(1,N+1):
    A=E-V[n]
    w.append((A*w[-1][0]-w[-1][1],w[-1][0])); z.append((A*z[-1][0]-z[-1][1],z[-1][0]))
R=[sqrt(a*a+b*b) for a,b in w]; al=[(w[n][0]*z[n][0]+w[n][1]*z[n][1])/R[n]**2 for n in range(N+1)]
assert all(abs(w[n][0]*z[n][1]-w[n][1]*z[n][0]-1)<mpf(10)**-60 for n in range(N+1))
assert all(abs(al[n]-al[n-1])<=M/(R[n-1]*R[n]) for n in range(1,N+1))
a=al[N]; S=[mpf(0)]*(N+2)
for j in range(N,0,-1): S[j]=S[j+1]+1/(R[j-1]*R[j])
ok=True; big=0
for n in range(1,N//2):
    U=sqrt((z[n][0]-a*w[n][0])**2+(z[n][1]-a*w[n][1])**2)
    ok&=(U<=M*R[n]*S[n+1]+1/R[n]+mpf(10)**-100); big=max(big,U*R[n])
print("Lemma 3.4: (3.7),(3.8) hold:",ok,"; max |U_n| R_n for n<750 =",mp.nstr(big,6),"; log R_E(750)/750 =",mp.nstr(log(R[750])/750,5))
