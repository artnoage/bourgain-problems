# PDE, data q_j(0)=(A j^-M)^{1/2} zeta_j, j<=12, the same zeta for all A; T = 20/A^2 (tau=A^2 t<=20). Largest relative change of the actions of the modes 4,7,8.
import random, subprocess, math, re
from concurrent.futures import ThreadPoolExecutor
random.seed(20261231)
M=3.0
Z=[[(random.uniform(.5,1),random.uniform(0,2*math.pi)) for _ in range(12)] for _ in range(3)]
jobs=[]
for b in (0,1):
    for z in range(3):
        for A in (0.16,0.08,0.04,0.02):
            args=["./resonant64",str(b),"1",str(20/A**2),"0.001","12"]
            for j in range(1,13): args+= [str(j),repr(A*j**-M*Z[z][j-1][0]),repr(Z[z][j-1][1])]
            jobs.append((b,z,A,args))
def run(x):
    o=subprocess.run(x[3],capture_output=True,text=True).stdout
    d={int(m[0]):max(float(m[1]),float(m[2])) for m in re.findall(r"mode (\d+): .*?relative change -([\d.]+) \+([\d.]+);",o)}
    return x[:3],d
with ThreadPoolExecutor(8) as ex: res=list(ex.map(run,jobs))
print("M=%g, T=20/A^2; entries: largest relative change of I_4, I_7, I_8"%M)
for b in (0,1):
    for z in range(3):
        print("f = %sy^2, data %d: "%("y+" if b else "",z)+"; ".join("A=%.2f: %.3f %.3f %.3f"%(A,d[4],d[7],d[8]) for (bb,zz,A),d in res if bb==b and zz==z))
