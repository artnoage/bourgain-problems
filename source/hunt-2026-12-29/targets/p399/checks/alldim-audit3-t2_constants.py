# Bookkeeping test of Lemma 2.4: draw the "given" constants at random, build the derived ones in the order of the text,
# then test every inequality that the proof uses (for rho >= C33 computed below). logs base 2 where needed.
import numpy as np, math
rng=np.random.default_rng(7)
def run():
    # given: c_d, C_K, c_phi, c11, L1, N1->C0->L2, C18, gamma0, N(.) , kappa0, r_*
    c_d=10**rng.uniform(-2,0); C_K=10**rng.uniform(0,2); c_phi=10**rng.uniform(-2,-0.01)
    c11=10**rng.uniform(-3,math.log10(1/16)); L1=10**rng.uniform(0,3); N1=rng.integers(1,20)
    C0=86*N1**2; C18=max(2*L1,8*math.sqrt(2*C0)); g0=c11/(48*L1)
    kap=10**rng.uniform(-3,-0.01); rs=10**rng.uniform(-3,-0.01)
    c25=c11/16; Cg=C_K*math.log(C_K/g0); c27=min(.25,c_d*c25/(40*Cg*C18)); D=1+80*c25/(c27**2*math.sqrt(c_phi))
    N5=int(10**rng.uniform(0,6)); q1=2*math.ceil(5/(kap**2*c_phi))
    Thmin=max(1,160*N5*q1*c25/c27**2)
    # nu1 = kap/16*2^-Theta  : use logs, as Theta is astronomically large
    Th=Thmin*(1+rng.uniform(0,1)); Th=max(Th,1.0001)
    log2nu=math.log2(kap/16)-Th
    # work with symbolic scale: set nu=2^log2nu; all quantities below are ratios in which nu cancels
    r=math.exp(rng.uniform(math.log(rs),math.log(3)))
    # choose rho so large that n_T is huge and additive constants are negligible: treat X:=nu*rho as free large number
    bad=[]
    for X in (10**rng.uniform(8,12)/(c25*rs),):           # X = nu1*rho = H
        H=X; nT=math.floor(c25*r*H); Np=10*nT
        # N'/sigma <= (D-1) sqrt(c_phi) rho ; sigma=delta r/8, delta=c27^2 nu ; ratio to rho: (N'/sigma)/rho = 8 N'/(c27^2 nu r rho)=8N'/(c27^2 r H)
        if 8*Np/(c27**2*r*H)/math.sqrt(c_phi) > (D-1)*(1+1e-12): bad.append('2.5')
        p=2*math.ceil(Np/(2*Th))
        if p>Np/Th+2+1e-9: bad.append('p')
        if Th*p < Np-1e-6: bad.append('Theta p>=N')
        # kernel radius: N5 p q1/rho <= delta r/8  <=> N5 p q1 <= c27^2 nu r rho/8 = c27^2 r H/8 ; needs "rho large" for the +2
        slack=N5*(Np/Th+2)*q1/(c27**2*r*H/8)
        lim=N5*(Np/Th)*q1/(c27**2*r*H/8)
        if lim>0.5*(1+1e-9): bad.append('radius main term %g'%lim)
        # Kovrijkine cost 5 C_g delta r ell, ell=C18 sqrt(H rho)= C18 H/sqrt(nu); delta=c27^2 nu -> in units sqrt(delta) r H : 5 C_g C18 c27
        if 5*Cg*C18*c27 > c_d*c25/8*(1+1e-12): bad.append('kov')
        # support of FT: n_T/b <= 2 c25 H = c11 H/8
        for dl in (1e-9,1/16): 
            if nT/((.5+2*dl)*r) > c11*H/8*(1+1e-12): bad.append('ft')
        # 4^{n_T} 2^{-N'/2} = 2^{-3 n_T}
        if abs(2*nT-Np//2+3*nT)!=0: bad.append('ampl')
    return bad
tot=0
for i in range(200000):
    b=run()
    if b: tot+=1; print(b); 
    if tot>5: break
print("violations:",tot)
# F_S with q1 as in the text and a genuine phi-hat, d=2: phi-hat bound (1+c_phi|eta|^2)^-1
