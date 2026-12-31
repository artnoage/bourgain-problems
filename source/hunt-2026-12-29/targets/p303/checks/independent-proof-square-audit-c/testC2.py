from prop63 import *
import time
for case,kind in [(1,'saddle'),(1,'ext'),(2,'saddle')]:
    m=ExactModel(21,case,kind); d1=0.02
    # self-test of P: difference equation
    L=-7.0+0.3j; P0=Psums(m,L,2); P1=Psums(m,L+2j*np.pi,2); dl=deltas(m,L,2)
    print(case,kind,'P(L+2pi i)-P(L)-delta:',['%.1e/%.1e'%(norm((P1[i]-P0[i]-dl[i])[:2,:2]),norm(dl[i][:2,:2])) for i in range(3)]); sys.stdout.flush()
    ts=[2.0**-k*4e-3 for k in range(9)]
    hs=[]; Rl=[]
    for t in ts:
        L=np.log(t); R=Rs(m,t,d1); G=Gcal(m,t,L); hs.append(R-G); Rl.append(R)
    J=2 if case==1 else 3
    # fit polynomial of degree J through J+1 consecutive t's; look at prediction error at the next t, scaled by t^{J+1}
    def test(vals,name):
        for bn,(a,b) in {'xx':(slice(0,2),slice(0,2)),'xf':(slice(0,2),slice(2,4)),'ff':(slice(2,4),slice(2,4))}.items():
            out=[]
            for k in range(len(ts)-J-1):
                # Lagrange remainder: divided difference of order J+1 at t_k..t_{k+J+1}
                idx=range(k,k+J+2); dd=0
                for i in idx:
                    den=1.0
                    for q in idx:
                        if q!=i: den*=(ts[i]-ts[q])
                    dd=dd+vals[i][a,b]/den
                out.append(norm(dd))
            print('    ',name,bn,' divided diff. of order %d :'%(J+1),' '.join('%.3g'%x for x in out))
    test(hs,'R-G'); test(Rl,'R  '); sys.stdout.flush()
