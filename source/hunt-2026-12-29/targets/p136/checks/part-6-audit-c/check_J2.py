# J_2 is an integral of u_t = -u_xxx + 6 u u_x : the time derivative of the density is a total x-derivative (Euler operator = 0)
import sympy as sp
N=16
u=sp.symbols('u0:%d'%N)
def Dx(f): return sp.expand(sum(sp.diff(f,u[i])*u[i+1] for i in range(N-1)))
rhs=-u[3]+6*u[0]*u[1]
def ddt(f):
    r=[rhs]
    for i in range(1,8): r.append(Dx(r[-1]))
    return sp.expand(sum(sp.diff(f,u[i])*r[i] for i in range(5)))
def euler(f):
    tot=0
    for i in range(N-1):
        g=sp.diff(f,u[i])
        for _ in range(i): g=-Dx(g)
        tot+=g
    return sp.expand(tot)
R=sp.Rational
for name,d in {'J0':u[0]**2/2,'J1':u[1]**2/2+u[0]**3,'J2':u[2]**2/2+5*u[0]*u[1]**2+R(5,2)*u[0]**4}.items():
    print(name,'Euler(d/dt density)=',euler(ddt(d)))
print('control (wrong coefficient 4):',euler(ddt(u[2]**2/2+4*u[0]*u[1]**2+R(5,2)*u[0]**4))!=0)
