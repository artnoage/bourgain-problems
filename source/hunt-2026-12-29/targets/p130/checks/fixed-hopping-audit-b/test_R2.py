"""(R1)-(R4) again, with the correct constant C_a for every profile and log(1/A) >> log C_a, on a sparse grid up to 10^12."""
import math, random
random.seed(11)
beta=0.01; lstar=10; gamma0=1.0; C0=40/gamma0*(3*11/8+24+2); rho0=beta/(lstar*C0); M0=200
def logCa_power(M): # sup_r M log(1+r) - rho0 r
    r=M/rho0-1
    return M*math.log(1+r)-rho0*r
def run(name,f,lC,L):
    la=lambda x: L+f(x); rh=lambda x: C0*la(x)
    bad={'R1':0,'rho2':0,'R2':0,'R4':0,'R3':0}; n=0; worst=0
    for _ in range(200000):
        s=random.choice([-1,1]); k=s*int(10**random.uniform(0,13)); l=random.choice([1,2,5,10])
        j=k+int(random.uniform(-1,1)*l*rh(k))
        n+=1
        for t in (1,-1):
            if -t*la(j)>lC-(t-beta)*la(k)+1e-6: bad['R1']+=1
        if rh(j)>2*rh(k): bad['rho2']+=1
        worst=max(worst,abs(la(j)-la(k))/la(k))
        # R4
        if not abs(j-k)<=min(rh(j),rh(k)):
            if not(abs(j-k)>.5*rh(j) and abs(j-k)>.5*rh(k)): bad['R4']+=1
        # R2: A={k,p}, A_i={p or k, q_i}
        l=random.choice([1,2,5]); 
        def partner(c):
            p=c+int(random.uniform(-1,1)*l*rh(c)); return p if abs(p-c)<=l*min(rh(p),rh(c)) else c
        A=[k,partner(k)]; U=A+[partner(random.choice(A)) for _ in range(6)]
        d=max(U)-min(U)
        if any(d>10*l*rh(q)*(1+1e-12) for q in U): bad['R2']+=1
    print(f"{name:45s} logC={lC:9.1f} log1/A={L:9.1e}  n={n} viol={bad} max rel change log(1/a)={worst:.4f}")
for fac in (1.0,3.0,30.0):
    lC=logCa_power(M0)
    run("w^-M0",lambda x:M0*math.log(max(1,abs(x))),lC,fac*lC*2)
run("exp(-rho0|x|)",lambda x:rho0*abs(x),1.0,1e2)
run("flat up to 1e9, then exp(-rho0)",lambda x:max(0,rho0*(abs(x)-1e9)),1.0,1e2)
per=2e9
run("exp + triangle wave (slope +-rho0)",lambda x:max(0.0,rho0*abs(((x)%per)-per/2)+0.0*abs(x)),1.0,1e2)
