# brute-force check of Lemma 2.6 for e=7,8,9 (exact integer arithmetic) and evenness, plus use in 5.5, 5.6(7)
from math import gcd
def nrm(n,P): r=n%P; return min(r,P-r)
def pats(e):
    P=3**e; s=P//16
    g=lambda n:-1 if 8*nrm(n,P)<=P else 1
    p0=lambda n:-1 if nrm(n,P)<=s else 1
    S1={(2*r)%P for r in range(-s,s+1)}
    p1=lambda n:-1 if n%P in S1 else 1
    p2=lambda n:-1 if 0<nrm(n,P)<=2*s else 1
    return P,s,{'g':g,'p0':p0,'p1':p1,'p2':p2}
for e in (7,8,9):
    P,s,Pi=pats(e); P3,s3,Pi3=pats(e+1)
    assert P3==3*P
    Rm=[r for r in range(P) if 8*r>3*P and 8*r<5*P]; assert Rm==list(range(Rm[0],Rm[-1]+1)) and len(Rm)*5>=P
    Rp=[2*i for i in range(1,s//2+1)]; assert len(Rp)*100>=3*P and gcd(2,3*P)==1
    R0=[r for r in range(P) if 8*nrm(r,P)<=P]; assert len(R0)*5>=P
    Rms,Rps,R0s=set(Rm),set(Rp),set(R0)
    allp=dict(Pi); allp['g+']=Pi3['g']
    for n in range(-3*P,3*P+1):
        for k,f in allp.items():
            v=f(n); assert v==f(-n)
            if v==-1: assert n%P not in Rms
            else: assert n%(3*P) not in Rps
        if Pi['g'](n)==1: assert n%P not in R0s
    print(e,P,'s',s,'|R-|',len(Rm),P/5,'|R+|',len(Rp),3*P/100,'|R0|',len(R0),'6s+1<=P',6*s+1<=P,
      '2*(3P/400)<=|R+|',2*(3*P//400)<=len(Rp),' 2s_e >= 1.7e-3 P', 2*s>=1.7e-3*P)
