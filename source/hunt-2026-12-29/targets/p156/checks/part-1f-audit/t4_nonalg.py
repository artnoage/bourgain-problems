"""T4. Is the exact resonance curve quantitatively non-algebraic at ALL energies near e_*?
For a finite block (nl=4,nr=5) and each of the M_* resonances X(Y) near x_* (followed continuously in Y over a window of length 0.03
free of zeros of the neighbours), compute sigma_min of the matrix of the monomials  y^i xi^j (i+j<=d) at 80 points, y in [-1,1] scaled window
variable, xi = X-x_* (NOT normalised), in high precision, and print m' = -log sigma_min / log lam.
Statement P(q) at the base scale needs: m' bounded (independent of lam and of the energy).  Energies: nu = -mu c_* + s lam^-a."""
import os
os.environ['DPS']='200'
from t2_exact import *
import mpmath as m, sys
mp.dps=190
def sigma_min(M):
    # smallest singular value by inverse iteration on the QR factor (high precision)
    Q,R=m.qr(M,mode='skinny')
    n=R.cols
    x=m.matrix([mpf(1)/(i+1)+mpf(i*i%7)/9 for i in range(n)])
    val=None
    for it in range(12):
        # R^H y = x  (forward), R z = y (backward)
        y=[mpf(0)]*n
        for i in range(n):
            y[i]=(x[i]-sum(m.conj(R[k,i])*y[k] for k in range(i)))/m.conj(R[i,i])
        z=[mpf(0)]*n
        for i in range(n-1,-1,-1):
            z[i]=(y[i]-sum(R[i,k]*z[k] for k in range(i+1,n)))/R[i,i]
        nn=m.norm(m.matrix(z)); x=m.matrix([q/nn for q in z]); val=1/m.sqrt(nn)
    return val
def track(P,Ms,Yc,h,npt,nu,mu,nl,nr,tc):
    e=P['es']+nu
    def Phi(xi,Y): return P['v'](P['xs']+xi)-e-mu*cf(P,P['xs']+xi,Y,e,mu,nl,nr)
    pts=[Yc+h*(2*mpf(i)/(npt-1)-1) for i in range(npt)]
    cur=roots_near(P,Ms,pts[0],nu,mu,nl,nr,tc)
    curves=[[z] for z in cur]
    for Y in pts[1:]:
        new=roots_near(P,Ms,Y,nu,mu,nl,nr,tc)
        # match by nearest neighbour
        used=set()
        for c in curves:
            j=min((j for j in range(len(new)) if j not in used),key=lambda j:abs(new[j]-c[-1])); used.add(j); c.append(new[j])
    return pts,curves
if __name__=='__main__':
    sel=sys.argv[1:] or list(POT)
    nl,nr=4,5
    for nm in POT:
        if not any(nm.startswith(s+' ') for s in sel): continue
        P,Ms=POT[nm]; tc=taylor_v(P,Ms+8); tc[0]=mpf(0); cs=P['cs']
        vals=[min(abs(P['v'](site(P,P['xs'],mpf(i)/400,j))-P['es']) for j in list(range(-nl,0))+list(range(1,nr+1))) for i in range(400)]
        win=[min(vals[(i+s)%400] for s in range(-7,8)) for i in range(400)]
        Yc=mpf(max(range(400),key=lambda i:win[i]))/400
        print(nm,'window centre %s, min |v(x_l)-e_*| on it %s'%(m.nstr(Yc,4),m.nstr(max(win),3)))
        for ex in ('inf',0.5,0.8,1,1.3,1.6,2,2.4,3,4):
            line=[]
            for lam in (mpf(10)**5,mpf(10)**8,mpf(10)**11):
                mu=lam**-2; nu=-mu*cs+(0 if ex=='inf' else mpf('0.83')*lam**(-mpf(ex)))
                pts,curves=track(P,Ms,Yc,mpf('0.015'),45,nu,mu,nl,nr,tc)
                worst={}
                for c in curves:
                    for d in (1,2,3):
                        rows=[[ ((Y-Yc)/mpf('0.015'))**i*xi**j for i in range(d+1) for j in range(d+1-i)] for Y,xi in zip(pts,c)]
                        s=sigma_min(m.matrix(rows))
                        worst[d]=max(worst.get(d,-10),float(-m.log(s)/m.log(lam)))
                line.append('lam=1e%d: %s'%(int(m.log10(lam)+0.5),' '.join('%.2f'%worst[d] for d in (1,2,3))))
            print('   a=%-4s  m\' for d=1,2,3:  %s'%(ex,'  |  '.join(line))); sys.stdout.flush()
