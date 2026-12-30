"""Case 'acc2 quadratic', side R, radius 0.03 of c10_test.py: where is the zero that lies almost on the circle?"""
import mpmath as mp
src=open('c10_test.py').read().split("if __name__ == '__main__':")[0]
exec(compile(src,'c10_test_mod','exec'))
mp.mp.dps=60
gold=(mp.sqrt(5)-1)/2
M=Model([(2,'1.7',0),(1,'0.4','0.7')],gold); K,q=32,24
x0,c,r=mp.mpf('0.223'),mp.mpf('0.11'),mp.mpf('0.03'); ec=[mp.mpf('-1.1'),mp.mpf(-2),mp.mpf(60)]
eh=lambda t: sum(a*(t-c)**i for i,a in enumerate(ec))
Q=lambda t: dets([M.v(x0+t+j*M.om) for j in range(1,K+1)],eh(t))[K]
def neg(t):
    d=None;n=0;e=eh(t)
    for j in range(1,K+1):
        d=(M.v(x0+t+j*M.om)-e)-(1/d if d is not None else 0); n+=d<0
    return n
N=6000
ts=[c-1.3*r+2.6*r*mp.mpf(k)/N for k in range(N+1)]
vals=[mp.re(Q(t)) for t in ts]
zs=[]
for a,b,fa,fb in zip(ts,ts[1:],vals,vals[1:]):
    if fa*fb<0:
        z=mp.findroot(lambda t: mp.re(Q(t)),(a,b),solver='anderson',tol=1e-80,maxsteps=200,verify=False); zs.append(z)
print('real zeros, tau=(t-c)/r:',[mp.nstr((z-c)/r,12) for z in zs])
print('change of the count at each zero:',[neg(z+mp.mpf(10)**-9)-neg(z-mp.mpf(10)**-9) for z in zs])
inside=[z for z in zs if abs(z-c)<r]
print('real zeros inside:',len(inside),' sum of changes inside:',sum(neg(z+mp.mpf(10)**-9)-neg(z-mp.mpf(10)**-9) for z in inside),' n(c+r)-n(c-r) =',neg(c+r)-neg(c-r))
import numpy as np
print('double precision counts (as in c10_test.py):',count(M,x0+c+r,eh(c+r),K,1),count(M,x0+c-r,eh(c-r),K,1))
# the form for the original circle as the sum of the residues at the zeros inside (all 7 are real and simple; the winding number is 7)
Nf=lambda t: dets([M.v(x0+t+j*M.om) for j in range(2,K+1)],eh(t))[K-1]
P=9
def form(zeros):
    H=mp.matrix(P,P)
    for z in zeros:
        tau=(z-c)/r; res=mp.re(Nf(z)/(mp.diff(Q,z)*r))
        for i in range(P):
            for j in range(P): H[i,j]+=res*tau**(i+j)
    return sorted([x for x in mp.eigsy(H,eigvals_only=True)],key=lambda x:-abs(x))
w=form(inside)
print('form from the residues at the zeros inside: eigenvalues',[mp.nstr(x,3) for x in w],' signature of the first 7:',sum(1 if x>0 else -1 for x in w[:7]))
