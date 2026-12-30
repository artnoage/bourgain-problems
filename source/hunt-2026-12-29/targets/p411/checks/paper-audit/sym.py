import sympy as sp
# 1. F = v2 + mu v + c'
L,Lt,N,Nt,ll,llt,mu,be,n1,n2=sp.symbols("L Lt N Nt ll llt mu beta n1 n2",real=True)
I=sp.I; pi=sp.pi
w=L+I*pi*(1-N); w2=Lt-I*pi*(1-Nt)
F=w2+mu*w-(llt+mu*ll-I*pi*(1-be)+I*pi*mu)
v=w-ll-I*pi*(1-n1); v2=w2-llt+I*pi*(1-n2)
c=I*pi*(n2-be-mu*n1)
print("F-(v2+mu v+c')=",sp.simplify(sp.expand(F-(v2+mu*v+c))))
print("Re F-(..)=",sp.simplify(sp.expand(F-((Lt-llt)+mu*(L-ll)+I*pi*(Nt-be-mu*N)))))
# 2. Pi
a,b,cc=sp.symbols("a b c")
P=1
for s in (1,-1):
    for t in (1,-1):
        P*=(s*a+t*mu*b+cc)
print("Pi check:",sp.expand(P-(cc**4-2*cc**2*(a**2+mu**2*b**2)+(a**2-mu**2*b**2)**2)))
# 3. jump of v^2
Lp,h=sp.symbols("Lp h",real=True)
vp=Lp+I*pi*h; vm=-Lp+I*pi*h
print("jump:",sp.expand(vp**2-vm**2-4*pi*I*h*Lp))
# 4. g'' formula
x=sp.symbols("x"); y=sp.Function("y")
q=sp.Function("q")
X,Y=sp.symbols("X Y")
qi=sp.symbols("a00 a10 a01 a20 a11 a02 a30 a21 a12 a03")
Q=qi[0]+qi[1]*X+qi[2]*Y+qi[3]*X**2+qi[4]*X*Y+qi[5]*Y**2+qi[6]*X**3+qi[7]*X**2*Y+qi[8]*X*Y**2+qi[9]*Y**3
g1=-sp.diff(Q,X)/sp.diff(Q,Y)
g2=sp.diff(g1,X)+sp.diff(g1,Y)*g1
R=sp.diff(Q,Y,2)*sp.diff(Q,X)**2-2*sp.diff(Q,X,Y)*sp.diff(Q,X)*sp.diff(Q,Y)+sp.diff(Q,X,2)*sp.diff(Q,Y)**2
print("g'' check:",sp.simplify(g2+R/sp.diff(Q,Y)**3))
# 5. expansions of m(z-E)
z,E,lam,m4=sp.symbols("z E lam m4")
u=sp.symbols("u")
m=lambda zz:1/zz+(2+2*lam**2)/zz**3+m4/zz**5
ser=sp.series(m(1/u-E).subs(E,E),u,0,4)
print("m(z-E) in u=1/z:",sp.simplify(ser.removeO()))
# constants
import mpmath as mp
c3=(mp.mpf(20)/21)**48
sig=c3/30; print("c3",c3,"sigma",sig,"sigma0",0.95/72,"0.8+48/960+c3-1",0.8+48/960+c3-1)
print("log(60/13)",mp.log(mp.mpf(60)/13),"2*log(512/7)",2*mp.log(mp.mpf(512)/7),"log2 121",mp.log(121,2))
print("13/log..",2/mp.log(mp.mpf(7)/6),"int",4*mp.sqrt(mp.mpf(1)/8))
print("N>=",1/(mp.mpf(4)**(mp.mpf(1)/100)-1))
print("2r at L=7:",2*mp.mpf(7)**(-0.75),"1-.75/1.01",1-0.75/1.01)
print("gamma/loglam:",2*mp.pi*(1/(2*mp.pi)-mp.mpf(1)/100-mp.mpf(1)/9600),"eps/(10h1)",mp.mpf(1)/100/(10*(1/(2*mp.pi)-mp.mpf(1)/100)))
print("4/b",4/0.95)
