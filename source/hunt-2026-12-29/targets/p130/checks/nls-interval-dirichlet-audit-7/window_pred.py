"""Test D. Divisor of the quadruple (5,14;10,11) at I_1=0.1 from the linearization at the standing wave (standing.py, 40 digits),
place of its zero as a function of I_5 (twist of a mode: -beta/2, beta = b+6 f2 m, m = I_1), and the exchange in the resonant system of the four modes
  i z_j' = dH/d conj(z_j),  H = D0 |z_5|^2 - (beta/4) sum |z_j|^4 + 3 f2 I_1 (z_5 z_14 conj(z_10 z_11) + c.c.),
with the data and the time T = 1e5 of the runs with the partial differential equation (window_res*.out)."""
import mpmath as mp, re, glob, math, cmath
src=open('standing.py').read().split("for b, f2, I1 in")[0]
exec(src)
D={}
for b,f2 in ((-1,-1),(-1,1),(1,1)):
    I=mp.mpf('0.1'); mu,nu,z0=freqs(I,mp.mpf(b),mp.mpf(f2))
    a,B,c,d=5,14,10,11
    kz=mp.mpf(1)/a**2+mp.mpf(1)/B**2-mp.mpf(1)/c**2-mp.mpf(1)/d**2
    div=nu[a]+nu[B]-nu[c]-nu[d]; beta=b+6*f2*I
    D[b,f2]=(float(div),float(beta))
    print(f"f={b}y+{f2}y^2, I_1=0.1: divisor of (5,14;10,11) = {mp.nstr(div,8)} = {mp.nstr(div/I**2/kz,6)} I_1^2 kappa.z; beta(m) = {mp.nstr(beta,4)}; zero of divisor-beta(I_5+I_14-I_10-I_11)/2 at I_5 = {mp.nstr(2*div/beta+mp.mpf('1e-5'),6)}")
def run(b,f2,I5,I1=0.1,Is=1e-5,phi14=1.5708,T=1e5,h=5.0):
    D0,beta=D[b,f2]; c=3*f2*I1
    z=[math.sqrt(I5),math.sqrt(Is)*cmath.exp(1j*phi14),math.sqrt(Is),math.sqrt(Is)]
    def F(z):
        z5,z14,z10,z11=z
        return [-1j*(D0*z5-beta/2*abs(z5)**2*z5+c*z14.conjugate()*z10*z11 if isinstance(z14,complex) else 0),
                -1j*(-beta/2*abs(z14)**2*z14+c*complex(z5).conjugate()*z10*z11),
                -1j*(-beta/2*abs(z10)**2*z10+c*z5*z14*complex(z11).conjugate()),
                -1j*(-beta/2*abs(z11)**2*z11+c*z5*z14*complex(z10).conjugate())]
    lo=hi=Is
    for _ in range(int(T/h)):
        k1=F(z); k2=F([x+h/2*k for x,k in zip(z,k1)]); k3=F([x+h/2*k for x,k in zip(z,k2)]); k4=F([x+h*k for x,k in zip(z,k3)])
        z=[x+h/6*(p+2*q+2*r+s) for x,p,q,r,s in zip(z,k1,k2,k3,k4)]
        A=abs(z[1])**2; lo=min(lo,A); hi=max(hi,A)
    return lo/Is-1,hi/Is-1
print("\nlargest relative change of I_14 for 0<=t<=1e5 (down, up):   resonant system of four modes  |  partial differential equation")
rows=set()
for fn in sorted(glob.glob('window_res*.out')):
    for l in open(fn):
        l=l.replace('y+y^2','y+ 1 y^2')
        m=re.match(r'f=\s*(-?\d+)\s*y\s*\+\s*(-?\d+)\s*y\^2,\s*I_5=\s*([0-9.e+-]+):.*?mode 14: I in \[\S+ \S+\], relative change (\S+) (\S+);',l)
        if m: rows.add((int(m[1]),int(m[2]),float(m[3]),float(m[4]),float(m[5])))
for r in sorted(rows):
    e=run(*r[:3])
    print(f"f={r[0]:+d}y{r[1]:+d}y^2  I_5={r[2]:.2e}:  {e[0]:+.3f} {e[1]:+.3f}  |  {r[3]:+.3f} {r[4]:+.3f}")
