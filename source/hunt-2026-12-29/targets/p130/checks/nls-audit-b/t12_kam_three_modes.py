# Second toy run of Section 4.5-4.7: three modes, I=(1,2^-10,2^-20), terms I_k y_k f(theta) with the SAME size f for all k (no decay in k),
# a resonance l=(0,1,-1) that survives several steps (postponed again and again, amplified by 1/rho_n each time) and one that is exact at all steps
# with coefficient zero.  Checks: r_n behaviour, final invariance residual, frequencies, exactness.
import re
src=open('t7_kam_toy.py').read()
src=src.replace("N=2; I=[mp.mpf(1),mp.mpf(1)/50]","N=3; I=[mp.mpf(1),mp.mpf(2)**-10,mp.mpf(2)**-20]")
src=src.replace("CUT=mp.mpf(2)**(-330); DEG=5","CUT=mp.mpf(2)**(-260); DEG=3")
# frequencies: l=(0,1,-1) has l.omega = 2^-28 -> resonant at steps with chi_{n+1}>2^-28 : m_{n+1}=15,19,24 (chi=2^-14.85,2^-18.8,2^-23.8), removed when m=30
src=src.replace("om=[mp.sqrt(2)+mp.mpf(2)**(-18), mp.sqrt(2)/2]           # l=(1,-2): l.omega=2^-18",
 "om=[mp.sqrt(2),mp.sqrt(5)/3+mp.mpf(2)**(-28),mp.sqrt(5)/3]")
i=src.index("R0=tot("); j=src.index("z2=(0,0)")
newR='''z3=(0,0,0)
def E(k): return tuple(1 if a==k else 0 for a in range(3))
R0=tot(cosm((1,0,0),z3,e*I[0]),cosm((1,-1,0),z3,e*I[1]),cosm((1,0,-1),z3,e*I[2]),
       cosm((0,1,-1),z3,mp.mpf(2)**(-5*m0-75)*I[2],.7),
       cosm((1,-1,0),E(0),e*I[1]),cosm((1,-1,0),E(1),e*I[1]),cosm((1,-1,0),E(2),e*I[2]),
       cosm((1,0,0),E(0),e*I[0],.1),cosm((1,0,0),E(1),e*I[1],.2),cosm((1,0,0),E(2),e*I[2],.5),
       {(z3,E(0)):e*I[0]*mp.mpf('.7'),(z3,E(1)):-e*I[1]*mp.mpf('.4'),(z3,E(2)):e*I[2]*mp.mpf('.9')})
q=mp.mpf(2)**(-4*m0)
Q0=tot({(z3,(2,0,0)):q*I[0],(z3,(1,1,0)):-q*I[1]*mp.mpf('.6'),(z3,(0,0,2)):q*I[2]*mp.mpf('.8'),(z3,(0,1,1)):q*I[2]*mp.mpf('.5')},
       cosm((1,0,0),(0,1,1),q*I[2],.9),cosm((1,-1,0),(1,0,1),q*I[2],.4))
'''
src=src[:i]+newR+src[j:]
src=src.replace("z2=(0,0)","z2=(0,0,0)").replace("for n in range(6):","for n in range(6):")
src=src.replace("ms=[m0]","ms=[m0]")
exec(src)
