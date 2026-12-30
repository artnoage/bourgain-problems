# Numerical check of the expansion used in the second derivation of Lemma 25.3(ii),(iii): psi_{+-}=psi +- s xi + r, ||r||=O(s^2+s3); xi=(1/2) S h'(t_*) psi
from mpmath import mp, mpf, matrix, cos, sin, pi, sqrt, eigsy, nstr
from onep import h1, ip, om
mp.dps=40
L=18; lam=6; p=0; eta=mpf(0); ts=(-eta-p*om)/2; N=2*L+1
s3=mpf(10)**-7
E3,Q3=eigsy(h1(s3,ts,lam,L,p))
for a in (6,8,10):
    lab=lambda b: max(range(N),key=lambda j:abs(Q3[b+L,j]))
    ja=lab(a); psi=[Q3[i,ja] for i in range(N)]; sg=1 if psi[a+L]>0 else -1; psi=[sg*x for x in psi]
    hp=[-2*pi*sin(2*pi*(ts+(i-L)*om)) for i in range(N)]
    xi=[mpf(0)]*N; w=0
    for b in range(1,L+1):                      # same side of p/2=0
        if b==a: continue
        j=lab(b); v=[Q3[i,j] for i in range(N)]
        c=ip(v,[x*y for x,y in zip(hp,psi)])/(E3[ja]-E3[j])/2
        xi=[x+c*y for x,y in zip(xi,v)]
    print('a=%d |xi|=%s  <psi,h\'psi>=%s'%(a,nstr(sqrt(ip(xi,xi)),5),nstr(ip(psi,[x*y for x,y in zip(hp,psi)]),12)))
    for s in (mpf(10)**-2,mpf(10)**-3,mpf(10)**-4,mpf(10)**-5):
        out=[]
        for sgn in (1,-1):
            E,Q=eigsy(h1(sgn*s,ts,lam,L,p)); j=max(range(N),key=lambda j:abs(Q[a+L,j])); v=[Q[i,j] for i in range(N)]
            if ip(v,psi)<0: v=[-x for x in v]
            r=[x-y-sgn*s*z for x,y,z in zip(v,psi,xi)]
            out.append((nstr(sqrt(ip(r,r)),3),nstr(sqrt(ip([x-y for x,y in zip(v,psi)],[x-y for x,y in zip(v,psi)])),3)))
        print('   s=%s  |psi_+-psi-s xi|, |psi_+-psi|: %s   |psi_--psi+s xi|, |psi_--psi|: %s'%(nstr(s,2),out[0],out[1]))
