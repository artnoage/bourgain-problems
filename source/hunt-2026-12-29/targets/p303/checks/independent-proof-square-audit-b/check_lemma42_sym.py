"""Lemma 4.2: action of E<->W, N<->S, C->conj(C) (which keep the normal form at x_1) on the sign data of each class; transitivity."""
import numpy as np
from check_lemma42 import random_class, coin, Kof, rng
PEW = np.eye(4)[[1,0,2,3]]; PNS = np.eye(4)[[0,1,3,2]]
sg = lambda t: int(np.sign(t))
def cls(K, a, b):
    """class and sign vector computed from K only"""
    n = np.hypot(a,b); ah,bh=a/n,b/n
    p,q,x,y = K[0,0].real,K[1,1].real,K[0,1].real,K[0,1].imag
    dQ=p*q-x*x; dK=dQ-y*y; Kp=K[:2,:2]; k=K[:2,2]; K33=K[2,2].real
    adj=np.array([[q,-(x+1j*y)],[-(x-1j*y),p]]); m=(adj@k).real
    if abs(q)<1e-9:
        cp=K33*dK-(k.conj()@adj@k).real-p*m[0]**2/x**2-2*m[0]*m[1]/x
        return ("C+" if p*cp>0 else "C-"),(sg(p),sg(x))
    # centre of the conic: Q r = m
    r0=np.linalg.solve(np.array([[q,-x],[-x,p]]),m)
    P0=K33*dK-((k-r0).conj()@adj@(k-r0)).real
    assert abs(P0)<1e-8,(P0,)
    if abs(dK)<1e-9:
        lam=sg(p); ev=np.linalg.eigvalsh(Kp); lam=ev[np.argmax(np.abs(ev))]
        w,V=np.linalg.eigh(Kp); z=V[:,np.argmax(np.abs(w))]     # |z|=1, K'=lam z z^*
        rho=k-r0; mu=np.vdot(z,rho); assert np.linalg.norm(rho-mu*z)<1e-8
        return ("B>" if lam*K33>abs(mu)**2 else "B<"),(sg(lam),sg(y))
    if dQ<0: return ("SS+",(sg(p),sg(x))) if p*q>0 else ("SS-",(sg(p),))
    return ("EE+",(sg(p),)) if dK>0 else ("EE-",(sg(p),sg(y)))
expected={"SS+":4,"SS-":2,"EE+":2,"EE-":4,"B>":4,"B<":4,"C+":4,"C-":4}
for name in expected:
    act={}
    for rep in range(200):
        K,a,b,kap,data=random_class(name); C=coin(K,a,b)
        c0,s0=cls(K,a,b); assert c0==name,(c0,name)
        for g,C2 in (("EW",PEW@C@PEW.T),("NS",PNS@C@PNS.T),("CC",C.conj())):
            c1,s1=cls(Kof(C2,a,b),a,b); assert c1==name
            act.setdefault((g,s0),set()).add(s1)
    assert all(len(v)==1 for v in act.values())
    states={k[1] for k in act}; start=next(iter(states)); orb={start}; new={start}
    while new:
        new={next(iter(act[(g,s)])) for s in new for g in ("EW","NS","CC")}-orb; orb|=new
    print(name,"sign patterns seen",len(states),"(expected",expected[name],") orbit",len(orb))
