"""zeros of the coefficients of y and 1/y in p_C (poles of the residue form on the second sheet), seen from the A_2 point k_1=0, for the coins of crittest.py; and N(8pi)-N(0) for two radii of the spiral"""
import sys, numpy as np, cmath, math, mpmath as mp
import crittest as T, sixfold as S
for seed in (1,2,3):
    X=T.A2(seed); C=X.C0; m=lambda *s: S.minor(C,s)
    A_=[-m(0,1,2)-m(2), m(0,2), m(1,2)]; Ap=[-m(0,1,3)-m(3), m(0,3), m(1,3)]        # z=1: A = a1 x + a0 + a-1/x
    out=[]
    for co in (A_,Ap):
        r=np.roots([complex(co[1]),complex(co[0]),complex(co[2])]); out+= [(-1j*cmath.log(x)) for x in r]
    print('seed',seed,'poles on the second sheet at k_1 =',['%.3f%+.3fi (|k|=%.3f)'%(k.real,k.imag,abs(k)) for k in out],flush=True)
