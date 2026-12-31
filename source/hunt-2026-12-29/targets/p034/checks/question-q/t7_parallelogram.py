# Test of rho(chi+chi')rho(chi-chi') >= rho(chi)^2 rho(chi')^2 for rho = normalised Fourier coefficients of exp(sum J_t Re t), J_t>=0,
# in Z, Z^2 (torsion-free), with 40 digits; and of the analogous statement in groups with 2-torsion (where the proof does not apply).
import mpmath as mp, random, itertools
mp.mp.dps=40
random.seed(11)
def coeffs(T,J,mod=None,R=26):
    r=len(T[0]); d={(0,)*r:mp.mpf(1)}
    for t,Jt in zip(T,J):
        I=[mp.besseli(j,Jt) for j in range(R+1)]
        new={}
        for x,c in d.items():
            for j in range(-R,R+1):
                v=I[abs(j)]*c
                if v<mp.mpf(10)**(-34): continue
                y=tuple(a+j*b for a,b in zip(x,t))
                if mod: y=tuple(a%m if m else a for a,m in zip(y,mod))
                new[y]=new.get(y,mp.mpf(0))+v
        d=new
    z=d[(0,)*r]
    return {x:c/z for x,c in d.items()}
def check(T,J,W,mod=None):
    rho=coeffs(T,J,mod); r=len(T[0])
    red=(lambda y: tuple(a%m if m else a for a,m in zip(y,mod))) if mod else (lambda y:y)
    win=[x for x in rho if (mod or all(abs(a)<=W for a in x)) and rho[x]>mp.mpf(10)**(-12)]
    if len(win)>60: win=random.sample(win,60)
    worst=mp.mpf(10)
    for x in win:
        for y in win:
            p=red(tuple(a+b for a,b in zip(x,y))); m=red(tuple(a-b for a,b in zip(x,y)))
            L=rho.get(p,mp.mpf(0))*rho.get(m,mp.mpf(0)); Rr=rho[x]**2*rho[y]**2
            if Rr<mp.mpf(10)**(-24): continue
            worst=min(worst,L/Rr)
    return worst
wmin=mp.mpf(10); n=0
for it in range(60):
    r=random.choice([1,1,2])
    T=[tuple(random.randint(-6,6) for _ in range(r)) for _ in range(random.randint(1,4))]
    T=[t for t in dict.fromkeys(T) if any(t)]
    if not T: continue
    J=[mp.mpf(random.choice([0.05,0.2,0.7,1.5,3,6])) for _ in T]
    w=check(T,J,40); wmin=min(wmin,w); n+=1
print("torsion-free: cases",n,"min of lhs/rhs =",mp.nstr(wmin,20),"(must be >=1)")
wmin=mp.mpf(10); n=0
for it in range(40):
    mod=random.choice([(3,),(5,),(9,),(15,),(3,3),(7,3)])
    T=[tuple(random.randrange(m) for m in mod) for _ in range(random.randint(1,4))]
    T=[t for t in dict.fromkeys(T) if any(t)]
    if not T: continue
    J=[mp.mpf(random.choice([0.05,0.2,0.7,1.5,3])) for _ in T]
    w=check(T,J,40,mod); wmin=min(wmin,w); n+=1
print("odd torsion: cases",n,"min of lhs/rhs =",mp.nstr(wmin,20))
wmin=mp.mpf(10); n=0
for it in range(60):
    mod=random.choice([(2,),(4,),(6,),(2,2),(2,4),(2,2,2)])
    T=[tuple(random.randrange(m) for m in mod) for _ in range(random.randint(1,4))]
    T=[t for t in dict.fromkeys(T) if any(t)]
    if not T: continue
    J=[mp.mpf(random.choice([0.05,0.2,0.7,1.5,3])) for _ in T]
    w=check(T,J,40,mod); wmin=min(wmin,w); n+=1
print("with 2-torsion (not claimed): cases",n,"min of lhs/rhs =",mp.nstr(wmin,20))
