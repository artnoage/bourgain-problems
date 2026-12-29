"""CERTIFICATE: R(C_*) has three different eigenvalues, C_* = (1/3)[[1,2,2],[2,-2,1],[2,1,-2]] (oriented triangular lattice).
Exact rationals for the first-return amplitudes, Arb balls (python-flint) for everything else. Notation as in RESULT.md, Section 5.

 x = 3*omega in (0,pi), tau = tan(x/2) = (z^3+12 z)/16, z>0.
 mu_z = ds/(|s|(16+s^2)Y) on s>z and s<-4tau, Y^2=(s^3+12s-16tau)/(s+4tau)
 det rho_e = (288/pi^2) (m0 m2 - m1^2),  rho_- = (4/pi) int Y^2 dmu
 s = z+v^2 :  dmu = hp dv, hp = 2 sqrt(s+4tau)/(s(16+s^2)sqrt(s^2+sz+z^2+12))
 s = -sig, sig = 4tau+v^2 : dmu = hm dv, hm = 2 v^2/(sig(16+sig^2)sqrt(sig^3+12sig+16tau))
Both functionals are monotone in the measure, so densities are replaced by lower bounds, constant on v-cells and valid for a whole z-cell."""
import sys
from fractions import Fraction as F
from multiprocessing import Pool
from flint import arb, ctx, fmpq, acb
from exactR import RN, run
ctx.prec=80
def q(a): a=F(a); return arb(fmpq(a.numerator,a.denominator))
def ball(a,b): return arb(q((F(a)+F(b))/2),q((F(b)-F(a))/2)) if a!=b else q(a)
C1,C2=F(3,16),F(-1,8)                       # weight pi(x)=1+2 C1 cos x+2 C2 cos 2x
# ---- grids (exact dyadic rationals)
def grid(a,b,ratio):
    g=[F(a)]
    while g[-1]<b: g.append(F(round(float(g[-1])*ratio*2**40),2**40))
    return g
VG=[F(0)]+grid(F(1,512),64,1.012)
ZG=[F(0)]+grid(F(1,64),16,1.006); Z=ZG[-1]
W1=[q(VG[j+1])-q(VG[j]) for j in range(len(VG)-1)]
W3=[(q(VG[j+1])**3-q(VG[j])**3)/3 for j in range(len(VG)-1)]
W5=[(q(VG[j+1])**5-q(VG[j])**5)/5 for j in range(len(VG)-1)]
VQ=[q(v) for v in VG]; VB=[ball(VG[j],VG[j+1]) for j in range(len(VG)-1)]
pi=arb.pi()
def low(t):
    t=t.lower(); return t if t>0 else arb(0)
def xof(z): return 2*((z**3+12*z)/16).atan()
def Pint(x): return x+2*q(C1)*x.sin()+q(C2)*(2*x).sin()      # antiderivative of the weight
def cell(i):
    za,zb=ZG[i],ZG[i+1]; zz=ball(za,zb); tau=(zz**3+12*zz)/16; t4=4*tau
    A=[arb(0)]*3; B=[arb(0)]*3; rm=arb(0)
    for j in range(len(W1)):
        v=VQ[j+1]; s=zz+v*v                                  # hp is decreasing in v: right end point
        h=low(2*(s+t4).sqrt()/(s*(16+s*s)*(s*s+s*zz+zz*zz+12).sqrt()))
        A[0]+=h*W1[j]; A[1]+=h*W3[j]; A[2]+=h*W5[j]
        # hm = v^2 * k, k decreasing in v; v^2 integrated exactly against k(right end point)
        sg=t4+v*v; c=(sg**3+12*sg+16*tau).sqrt()
        k=low(2/(sg*(16+sg*sg)*c))
        B[0]+=k*W3[j]; B[1]+=k*W5[j]; B[2]+=k*(VQ[j+1]**7-VQ[j]**7)/7
        # rho_-: plus part 2 v^2 * sqrt(s^2+sz+z^2+12)/(sqrt(s+4tau) s (16+s^2)); minus part 2 sqrt(sig^3+12 sig+16 tau)/(sig(16+sig^2))
        vb=VB[j]; sb=zz+vb*vb; 
        if j>0 or za>0:
            rm+=low((sb*sb+sb*zz+zz*zz+12).sqrt()/((sb+t4).sqrt()*sb*(16+sb*sb)))*2*W3[j]
            gb=t4+vb*vb; rm+=low(2*(gb**3+12*gb+16*tau).sqrt()/(gb*(16+gb*gb)))*W1[j]
    g=q(za)+(q(za)**3+12*q(za))/4
    V=(A[0]*A[2]-A[1]**2)+(B[0]*B[2]-B[1]**2)+g*g*A[0]*B[0]+2*g*(A[1]*B[0]+A[0]*B[1])+A[2]*B[0]+2*A[1]*B[1]+A[0]*B[2]
    d=(288/pi**2*V).lower(); r=(4/pi*rm).lower()
    xa,xb=xof(q(za)),xof(q(zb))
    return ((Pint(xb)-Pint(xa))/pi*d.log()).lower().str(25,radius=False), ((xb-xa)/pi*r.log()).lower().str(25,radius=False), d.str(8), r.str(8)
if __name__=="__main__":
    # --- (1) exact part
    N=60; R=RN(N); pm=R[1][1]-R[1][2]; y=F(1,16)
    lam=(R[0][0]+4*y*R[0][1]+2*y*y*(R[1][1]+R[1][2]))/(1+2*y*y)
    assert R[0][1]==R[0][2]==R[1][0] and R[1][1]==R[2][2]
    print("exact R_60: odd return probability      >=",float(pm)); print("exact R_60: largest even eigenvalue     >=",float(lam))
    b=run(6,False); b3=[[F(b[3][i][j],27) for j in range(3)] for i in range(3)]; b6=[[F(b[6][i][j],729) for j in range(3)] for i in range(3)]
    # even block: det(1+b3 w+b6 w^2) on span(e0,e1+e2): entries M00, M0+, M+0, M++ with M0+M+0 = 2*M01*M10
    t1=b3[0][0]+b3[1][1]+b3[1][2]; t2=b6[0][0]+b6[1][1]+b6[1][2]; d2=b3[0][0]*(b3[1][1]+b3[1][2])-2*b3[0][1]*b3[1][0]
    m1=t1; m2=t2+d2-t1*t1/2
    print("log det M_e = m1 w + m2 w^2 + ..., m1, m2 =",m1,m2)
    # --- (2) integrals
    with Pool(8) as p: res=p.map(cell,range(len(ZG)-1),chunksize=8)
    I2=sum((arb(r[0]) for r in res),arb(0)); I1=sum((arb(r[1]) for r in res),arb(0))
    # tail z>=Z : V >= VZ/z^2, rho_- >= RZ/z^2, z<=(16tau)^(1/3)<=(32/y)^(1/3), y=pi-x
    ZZ=q(Z); e1,e2,e3=16/ZZ**2,12/ZZ**2,4/ZZ**2; A=[arb(0)]*3; rz=arb(0)
    for j in range(len(W1)):
        rr=1+VQ[j+1]**2; h=low(1/(rr*(rr*rr+e1)*(rr*rr+rr+1+e2).sqrt())); A[0]+=h*W1[j];A[1]+=h*W3[j];A[2]+=h*W5[j]
        rb=1+VB[j]**2; rz+=low(4*(rb*rb+rb+1).sqrt()/((1+e3*(rb+3)).sqrt()*rb*(rb*rb+e1)))*W3[j]
    LZ=(288/pi**2*(A[0]*A[2]-A[1]**2)).lower().log(); LR=(4/pi*rz).lower().log(); yZ=pi-xof(ZZ)
    assert LZ+arb(2)/3*(yZ/32).log()<0 and LR+arb(2)/3*(yZ/32).log()<0
    wmax=1-2*q(C1)*yZ.cos()+2*q(C2)*(2*yZ).cos(); assert wmax>0
    T2=wmax/pi*(yZ*LZ+arb(2)/3*yZ*((yZ/32).log()-1)); T1=1/pi*(yZ*LR+arb(2)/3*yZ*((yZ/32).log()-1))
    eps=arb(1)/10**15                                          # covers the rounding of the 25-digit strings returned by cell()
    I2=(I2+T2-eps).lower(); I1=(I1+T1-eps).lower()
    print("int pi log det rho_e >=",I2.str(12)," (tail",T2.str(6),")"); print("int log rho_-         >=",I1.str(12)," (tail",T1.str(6),")")
    ent=acb.integral(lambda x,a:(1+2*acb(q(C1))*x.cos()+2*acb(q(C2))*(2*x).cos())*(1+2*acb(q(C1))*x.cos()+2*acb(q(C2))*(2*x).cos()).log(analytic=a),0,acb(pi)).real/pi
    print("int pi log pi =",ent.str(12))
    S=(I2/2-q(C1)*q(m1)-q(C2)*q(m2)-ent).exp().lower(); need=((1-q(lam))*(1-q(pm))).sqrt()
    print("S >=",S.str(12)," needed >",need.str(12)); odd=(1-I1.exp()).upper()
    lmin=(1-S*S/(1-q(lam))).upper()
    print("smallest even eigenvalue <=",lmin.str(10)," < odd eigenvalue in [",q(pm).str(10),",",odd.str(10),"] < largest even eigenvalue >=",q(lam).str(10))
    print("CERTIFIED" if (lmin<q(pm) and odd<q(lam)) else "FAILED")
