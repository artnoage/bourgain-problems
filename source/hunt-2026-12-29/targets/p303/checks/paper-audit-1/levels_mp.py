import mpmath as mp
mp.mp.dps=60
def roots_mp(r0,r1,r2,dl):
    E=mp.expj(dl); m=16; vals=[]
    for k in range(m):
        W=mp.expj(2*mp.pi*k/m)
        p2=-r1; p1=1-W*E; p0=W*E*r1
        a=p2*p2; b=2*p2*p1-4*W*E*r0*E*r2; c=p1*p1+2*p2*p0+4*W*(E*r0*r0+E*r2*r2); d=2*p1*p0-4*W*r0*r2; e=p0*p0
        vals.append(256*a**3*e**3-192*a**2*b*d*e**2-128*a**2*c**2*e**2+144*a**2*c*d**2*e-27*a**2*d**4+144*a*b**2*c*e**2-6*a*b**2*d**2*e
          -80*a*b*c**2*d*e+18*a*b*c*d**3+16*a*c**4*e-4*a*c**3*d**2-27*b**4*e**2+18*b**3*c*d*e-4*b**3*d**3-4*b**2*c**3*e+b**2*c**2*d**2)
    co=[sum(vals[k]*mp.expj(-2*mp.pi*k*j/m) for k in range(m))/m for j in range(3,10)]
    return mp.polyroots(co[::-1],maxsteps=800,extraprec=600),co
