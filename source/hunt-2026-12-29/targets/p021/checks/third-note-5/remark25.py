import math, random
random.seed(11)
rho=[2**j for j in range(1,15)]; q=[1]
for r in rho: q.append(q[-1]*r)
def psi(n):
    return sum(rho[j-1]**2*(1-math.cos(2*math.pi*((n%q[j])/q[j]))) for j in range(1,15))
def osc(v): return (max(v)-min(v))/(max(v)+min(v))
for k in (4,8,16,32):
    best=9
    # exhaustive for N<=3000 and random up to 2^40; N0=0
    for N in list(range(1,3001))+[random.randrange(1,2**random.randint(12,40)) for _ in range(60000)]:
        o=osc([psi(N*l) for l in range(1,k+1)])
        if o<best: best,bN=o,N
    b2=min((osc([psi(a*q[j]+q[j+1]*l) for l in range(1,k+1)]),a,j) for j in range(6,10) for a in range(1,q[j+1]//q[j]) )
    print('k=%d: N0=0: best rel. oscillation %.4f (N=%d);  N0=a q_j, N=q_{j+1}: best %.5f (a=%d, j=%d)'%(k,best,bN,*b2))
