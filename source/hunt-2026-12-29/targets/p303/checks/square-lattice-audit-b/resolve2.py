"""The two coins (seed 11, fam 1, idx 413), (seed 12, fam 1, idx 434): all roots of Disc near w1 in 240-digit arithmetic, types between all real levels near w1."""
from bad413 import get
from badcheck2 import *
mp.mp.dps=240
def crit240(q,w1):
    D=[[mp.mpc(0)] for _ in range(5)]
    for a in range(3):
        for a2 in range(3): D[a+a2]=mpadd([D[a+a2],mpconv(q[a][1],q[a2][1]),mps(-4,mpconv(q[a][2],q[a2][0]))])
    e,d,c,b,a=D
    I=mpadd([mps(12,mpconv(a,e)),mps(-3,mpconv(b,d)),mpconv(c,c)])
    J=mpadd([mps(72,mpconv(mpconv(a,c),e)),mps(9,mpconv(mpconv(b,c),d)),mps(-27,mpconv(a,mpconv(d,d))),mps(-27,mpconv(e,mpconv(b,b))),mps(-2,mpconv(c,mpconv(c,c)))])
    P=mpadd([mps(4,mpconv(I,mpconv(I,I))),mps(-1,mpconv(J,J))])[4:21]
    r=mp.polyroots(P[::-1],maxsteps=20000,extraprec=3000,error=True)
    return r[0],r[1]
def main(cases):
  for seed,fam,idx in cases:
      C,pt=get(seed,fam,idx)
      M=mp.matrix(4,4)
      for i in range(4):
          for j in range(4): M[i,j]=mp.mpc(C[i,j])
      for _ in range(12): M=(M+(M.H)**-1)/2
      dt=mp.det(M); f=mp.exp(-1j*mp.arg(dt)/4); M=M*f; q=mpq(mpminors(M)); x,y,z=pt; z=mp.mpc(z)/f; w1=z*z; w1=w1/abs(w1)
      r,err=crit240(q,w1); print('coin',seed,fam,idx,'root error',mp.nstr(err,3))
      th=[]
      for t in sorted(r,key=lambda t:abs(t-w1)):
          on=abs(abs(t)-1)<mp.mpf(10)**-60
          print('   |w-w1| %s  |w|-1 %s  arg(w/w1) %s %s'%(mp.nstr(abs(t-w1),6),mp.nstr(abs(t)-1,6),mp.nstr(mp.arg(t/w1),8),'ON THE CIRCLE' if on else ''))
          if on: th.append(mp.arg(t/w1))
      th.sort(); 
      uniq=[]
      for t in th:
          if not uniq or abs(t-uniq[-1])>mp.mpf(10)**-50: uniq.append(t)
      n=len(uniq); out=[]
      for i in range(n):
          a=uniq[i]; b=uniq[(i+1)%n]+(2*mp.pi if i==n-1 else 0); out.append((mptype(q,w1*mp.expj((a+b)/2))[0],mp.nstr(b-a,3)))
      print('  types of the arcs between the levels on the circle (first arc begins at arg(w/w1)=%s):'%mp.nstr(uniq[0],5),out,flush=True)

if __name__=='__main__': main(((11,1,413),(12,1,434)))
