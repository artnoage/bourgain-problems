from badcheck import *
def get(seed,fam0,idx):
    rng=np.random.default_rng(seed)
    for fam in (1,2):
        done=0
        while done<700:
            C,pt=wallcoin(rng,fam)
            if not balanced(C): continue
            done+=1
            if (fam,done)==(fam0,idx): return C,pt
if __name__=="__main__":
  for seed,fam,idx in ((11,1,413),(12,1,434)):
      C,pt=get(seed,fam,idx)
      M,f=mpcoin(C); m=mpminors(M); q=mpq(m); x,y,z=pt; z=mp.mpc(z)/f; w1=z*z
      print('coin',seed,fam,idx,'|x|,|y|',abs(x),abs(y))
      print(' types at w1 e^{+-i del}:',[(k,mptype(q,w1*mp.expj(-mp.mpf(10)**-k)),mptype(q,w1*mp.expj(mp.mpf(10)**-k))) for k in (4,5,6,7,8,9,10,11,12,13,14)])
      # all roots of Disc near w1
      D=[[mp.mpc(0)] for _ in range(5)]
      for a in range(3):
          for a2 in range(3): D[a+a2]=mpadd([D[a+a2],mpconv(q[a][1],q[a2][1]),mps(-4,mpconv(q[a][2],q[a2][0]))])
      e,d,c,b,a=D
      I=mpadd([mps(12,mpconv(a,e)),mps(-3,mpconv(b,d)),mpconv(c,c)])
      J=mpadd([mps(72,mpconv(mpconv(a,c),e)),mps(9,mpconv(mpconv(b,c),d)),mps(-27,mpconv(a,mpconv(d,d))),mps(-27,mpconv(e,mpconv(b,b))),mps(-2,mpconv(c,mpconv(c,c)))])
      P=mpadd([mps(4,mpconv(I,mpconv(I,I))),mps(-1,mpconv(J,J))])[4:21]
      r=mp.polyroots(P[::-1],maxsteps=3000,extraprec=900,error=False)
      for t in sorted(r,key=lambda t:abs(t-w1))[:8]: print('   root of Disc: |w-w1| %s   |w|-1 %s   arg(w/w1) %s'%(mp.nstr(abs(t-w1),5),mp.nstr(abs(t)-1,5),mp.nstr(mp.arg(t/w1),5)))
      print('   min entries/minors',[mp.nstr(abs(m[s]),3) for s in ((0,2),(0,3),(1,2),(1,3))],'min |c_ij| %.3g'%abs(C).min())
