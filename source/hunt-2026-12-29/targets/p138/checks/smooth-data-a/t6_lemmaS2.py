# Toy check of the core estimate in part (A) of Lemma S.2 for r=4 with scaled-down M0 (the proof needs M0/4 > 11):
#  sum over (o1,o2) and signs of a_c^{1/2} a_o1^{1/2} a_o2^{1/2}  <=  C * a_n^{1/2} * A * sum_d <d>^{-10} [ (s_{n+d}/s_n)^{1/2}+(s_{-n+d}/s_n)^{1/2} ]
# c = the letter with the largest |mode|. abar_n=exp(-L(log<n>)) (A=1 here, homogeneous). s random as in (13.1).
import numpy as np
rng=np.random.default_rng(7)
def run(M0,Cs,al,R,NO,label,srandom=True):
    # modes |n|<=R tested, letters o with |o|<=NO (tail is negligible because of the decay), c up to R+2NO
    big=R+2*NO+5
    n=np.arange(-big,big+1); br=np.maximum(1,abs(n)).astype(float); t=np.log(br)
    L=Cs*((1+t)**(al+1)-1)/(al+1) if Cs*(1+0)>=M0 else None
    la=-L/2                                # log abar^{1/2}
    if srandom:
        S=rng.gamma(2.0,1.0,size=n.size); U=rng.random(n.size); i=np.floor(-np.log2(U)); s=S*2.0**(-i)
    else: s=np.ones(n.size)
    ls=0.5*np.log(s)
    off=big
    o=np.arange(-NO,NO+1)
    worst=0;arg=None
    dd=np.arange(-3*NO,3*NO+1)
    w10=np.maximum(1,abs(dd)).astype(float)**-10
    for m in range(0,R+1):
        O1,O2=np.meshgrid(o,o,indexing='ij')
        tot=0.0
        # (2.2) for r=4: signs: n(+), others: charges sum to -1: choices (c sign, o1 sign, o2 sign)
        for (sc,s1,s2) in ((-1,1,-1),(-1,-1,1),(1,-1,-1)):
            C=-(sc)*(m+s1*O1+s2*O2)       # m + sc*c + s1 o1 + s2 o2 = 0 -> c = -sc*(...)
            ok=(abs(C)>=np.maximum(abs(O1),abs(O2)))
            v=np.where(ok, la[C+off]+ls[C+off]+la[O1+off]+ls[O1+off]+la[O2+off]+ls[O2+off],-np.inf)
            tot+=np.exp(v-(la[m+off]+ls[m+off])).sum()
        rhs=0.0
        for sg in (1,-1):
            idx=sg*m+dd; good=abs(idx)<=big
            rhs+=(w10[good]*np.exp(ls[idx[good]+off]-ls[m+off])).sum()
        q=tot/rhs
        if q>worst: worst=q;arg=m
    print(f"{label}: M0={M0} C_*={Cs} al={al} R={R} random s={srandom}: sup ratio {worst:.4g} at n={arg}")
for sr in (False,True):
    run(60,60,0.0,400,60,"power",sr)
    run(60,60,0.3,400,60,"alpha",sr)
    run(60,60,0.6,400,60,"alpha",sr)
    run(60,60,0.6,1500,60,"alpha",sr)
    run(60,120,0.6,400,60,"alpha",sr)
