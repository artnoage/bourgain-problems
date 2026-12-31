# Independent test: H itself from the expansion of w (coefficient of l^{-5/2} is -H/16, mean value 0),
# second difference of H along the straight line I+t h  versus  48 sum rho_k p(mu_k)^2/|R(mu_k)|
import mpmath as mp, random
src=open('check10a.py').read().split("for N in (1,2,3,4,5):")[0]
exec(src)
random.seed(23)
def coeffs(e,N,P):
    # P/ sqrt(R) = l^{-1/2} (1+c1/l+c2/l^2+c3/l^3+...)
    x=[mp.mpf(1),0,0,0]
    def mul(a,b): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(4)]
    num=[P[i] if i<=N else mp.mpf(0) for i in range(4)]
    x=num
    for ei in e:
        x=mul(x,[mp.mpf(1),ei/2,3*ei**2/8,5*ei**3/16])
    return x
def H(e,N):
    P=solveP(e,N); c=coeffs(e,N,P); return 16*c[3]/5, c[1]
def acts(e,N):
    P=solveP(e,N)
    return None
for N in (1,2,3,4):
  for trial in range(3):
    e=mk(N); P=solveP(e,N); c1=coeffs(e,N,P)[1]
    # shift l -> l - s so that c1=0 : c1 is sum e/2 - sum mu ; shift by s changes c1 by -s/2
    s=2*c1; e=[x-s for x in e]; h=[mp.mpf(random.uniform(-1,1)) for _ in range(N)]
    P,Q,w,E=data(e,N); mu=roots(P); dP=[P[i]*(N-i) for i in range(N)]; p=pvec(e,N,P,h)
    form=48*sum(polyval(Q,m)/polyval(dP,m)*polyval(p,m)**2/abs(Rval(e,m)) for m in mu)
    t=mp.mpf('1e-5'); H0,c0=H(e,N); Hp,cp=H(flow(e,N,h,t,4),N); Hm,cm=H(flow(e,N,h,-t,4),N)
    print(N,trial,'c1',mp.nstr(c0,3),mp.nstr(cp,3),'formula',mp.nstr(form,12),'second diff of H',mp.nstr((Hp-2*H0+Hm)/t**2,12),
          ' first derivative',mp.nstr((Hp-Hm)/(2*t),10),'8 sum h e',mp.nstr(8*sum(a*b for a,b in zip(h,E)),10))
