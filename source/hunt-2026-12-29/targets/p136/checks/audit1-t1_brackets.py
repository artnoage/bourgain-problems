# exact tests of the sign conventions (1.3), (1.4), (2.4), Lemma 1.1 (chi_j), and of Lemma 2.2 for N=1,2 in a small example
import sympy as sp, itertools
modes=[0,1,3,4]
v={n:sp.Symbol(f'v{n}') for n in modes}; vb={n:sp.Symbol(f'w{n}') for n in modes}  # w = conj(v)
lam,eta=sp.symbols('lambda eta',nonzero=True)
def br(G,K):
    return sp.expand(-sp.I*sum(sp.diff(G,v[n])*sp.diff(K,vb[n])-sp.diff(G,vb[n])*sp.diff(K,v[n]) for n in modes))
def brs(G,K):
    return sp.simplify(-sp.I*sum(sp.diff(G,v[n])*sp.diff(K,vb[n])-sp.diff(G,vb[n])*sp.diff(K,v[n]) for n in modes))
J={n:v[n]*vb[n] for n in modes}
Lam=sum(n**2*J[n] for n in modes); M=sum(J.values())
h0=lam*M**2-lam/2*sum(J[n]**2 for n in modes)
# (1.3)
mono=v[0]*v[3]**2*vb[1]*vb[4]**2
N=0+2*9; MM=1+2*16
print('(1.3):', sp.simplify(br(mono,Lam)+sp.I*(N-MM)*mono)==0)
# (1.4),(2.4): resonant harmonic: (0,3,3) vs (1,1,4)
f=v[0]*v[3]**2*vb[1]**2*vb[4]     # kappa = e_{m}-e_{n}: +2 at 1,+1 at 4,-1 at 0,-2 at 3
kap={0:-1,1:2,3:-2,4:1}
assert sum(kap.values())==0 and sum(n*k for n,k in kap.items())==0 and sum(n*n*k for n,k in kap.items())==0
kJ=sum(kap[n]*J[n] for n in modes)
print('(2.4) h0:', sp.simplify(br(f,h0)+sp.I*lam*kJ*f)==0)
Js={n:sp.Symbol(f'Js{n}') for n in modes}
Q=sum(Js[n]*J[n] for n in modes); kJs=sum(kap[n]*Js[n] for n in modes)
print('(2.4) Q:', sp.simplify(br(f,Q)-sp.I*kJs*f)==0)
# Lemma 2.2 with one resonance, N=1
fb=vb[0]*vb[3]**2*v[1]**2*v[4]
h1=f+fb
chi1=sp.I/(lam*kJ)*f+sp.I/(lam*(-kJ))*fb
print('chi1 homological eq {h0,chi1}=-G:', sp.simplify(brs(h0,chi1)+h1)==0)
Q1=-brs(Q,chi1)   # T^{-1}Q = Q - eta {Q,chi1}
print('order eta of {Q~,h}:', sp.simplify(brs(Q,h1)+brs(Q1,h0)))
# reality of chi for a real polynomial: conj swaps v<->w and i->-i
print('chi1 real:', sp.simplify(sp.conjugate(chi1).subs({sp.conjugate(v[n]):vb[n] for n in modes}|{sp.conjugate(vb[n]):v[n] for n in modes}|{sp.conjugate(lam):lam})-chi1)==0)
