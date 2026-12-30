# Lemma 4.2/4.3: for s<1 the naive Lie series estimate diverges ( (q!)^{-s} against q^{(1+s)q} ), therefore: check numerically that the sum over the
# powers of t of the quasi-norms really is finite and within the bounds, up to high order (one and two modes), F at the largest allowed size.
exec(open('t2_norms.py').read().split("bad=0; T=0")[0])
import sys
random.seed(21); mp.mp.dps=60
C48=mp.mpf('7913.0516')
def scal(A,c): return {k:v*c for k,v in A.items()}
def run(N,Fshape,G,I,sig,d,QM):
    S=Sys(N,I,[mp.mpf(1)]*N,[mp.mpf(1)]*N)
    F=scal(Fshape,(c2*d**2/S.ham(Fshape,sig+3*d))**10)
    t=G; sums=[]; tot=mp.mpf(0)
    for q in range(1,QM+1):
        t=scal(S.pb(t,F),mp.mpf(1)/q)
        x=S.ham(t,sig); tot+=x; sums.append(x)
    bound=C48*d**-3*S.ham(F,sig+3*d)*S.ham(G,sig+3*d)
    comp=list(S.XF(F)); wt=S.fam(comp,sig+d)
    for q in range(2,QM+1):
        comp=[(k,scal(S.pb(x,F),mp.mpf(1)/q)) for k,x in comp]; wt+=S.fam(comp,sig+d)
    b2=8/d*S.ham(F,sig+3*d)
    return sums,tot/bound,wt/b2,S.ham(F,sig+3*d)
one=mp.mpf(1)
c=lambda l,m,z:{(tuple(l),tuple(m)):z,(tuple(-x for x in l),tuple(m)):mp.conj(z)}
for (N,F,G,I,QM) in [
  (1,add(c((1,),(1,),one),c((1,),(0,),one)),{((0,),(2,)):one},[one],40),
  (1,add(c((3,),(1,),one),c((1,),(0,),mp.mpc(0,1))),add({((0,),(5,)):one},c((7,),(3,),one)),[one],30),
  (2,add(c((1,-1),(1,0),one),c((1,1),(0,1),mp.mpf(1)/9)),{((0,0),(1,1)):one},[one,mp.mpf(1)/50],12)]:
    for d in (mp.mpf('.3'),mp.mpf('.05')):
        s_,r1,r2,nf=run(N,F,G,I,mp.mpf(0),d,QM)
        print("N",N,"delta",mp.nstr(d,3),"[[F]]=",mp.nstr(nf,4)," ratio G:",mp.nstr(r1,4)," ratio id:",mp.nstr(r2,4),
              " consecutive terms ratio at q=5,10,last:",[mp.nstr(s_[i]/s_[i-1],3) for i in (4,min(9,QM-1),QM-1)])
# the same with F far ABOVE the allowed size (to see where the series starts to grow)
S=Sys(1,[one],[one],[one]); F=add(c((1,),(1,),one),c((1,),(0,),one)); G={((0,),(2,)):one}
for eps in (mp.mpf(10)**-3,mp.mpf('.03'),mp.mpf('.1')):
    t=G; x=[]
    for q in range(1,41):
        t=scal(S.pb(t,scal(F,eps)),mp.mpf(1)/q); x.append(S.ham(t,mp.mpf(0)))
    print("eps",mp.nstr(eps,3),"terms q=1,10,20,40:",[mp.nstr(x[i],4) for i in (0,9,19,39)])
