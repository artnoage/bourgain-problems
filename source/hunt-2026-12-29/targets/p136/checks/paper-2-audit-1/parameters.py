"""Bookkeeping of the parameters (4.6)-(4.10) and of all comparisons of powers used in Sections 4-9.
Everything is computed with natural logarithms (float); 'margin' = log(right side) - log(left side), it must be > 0.
The absolute constants of the paper are replaced by CC (a sample value), which shows how large the slack is."""
import math
L2=math.log(2)
def run(name,ell,logOm,CC=1e3):
    # logs
    lOm=logOm; lk=-2*lOm; lG=2*lOm+math.log(ell); lvs=-100*lG; leps=-ell
    lmu=2*lvs+3*lk+2*leps; lsfl=-lmu/2
    # 1 <= 2^m mu^{1/2} Gamma^{-32} < 2
    m=math.ceil((-lmu/2+32*lG)/L2-1e-12)
    l2m=m*L2
    assert -1e-9<=l2m+lmu/2-32*lG<L2+1e-9
    lC=math.log(CC); lm=math.log(m+1)
    lf=lmu/2+40*lG; le=lmu-64*lG
    out=[]
    def le_(what,a,b): out.append((what,b-a))
    le_('Omega <= eps^{-1e-4}',lOm,1e-4*ell)
    le_('l <= Omega',math.log(ell),lOm)
    le_('l^3 <= Gamma',3*math.log(ell),lG)
    le_('Gamma <= Omega^3',lG,3*lOm)
    le_('kappa^-1 <= Gamma',-lk,lG)
    le_('Gamma^300 <= eps^{-0.09}',300*lG,0.09*ell)
    le_('mu^{1/2} <= eps',lmu/2,leps)
    le_('eps <= mu^{1/2} Gamma^102',leps,lmu/2+102*lG)
    le_('eps^2 <= mu Gamma^203',2*leps,lmu+203*lG)
    le_('eps Gamma^300 <= eps^0.9',leps+300*lG,0.9*leps)
    le_('m+1 <= 2 l',lm,math.log(2*ell))
    le_('2^m < 2 eps^-1 Gamma^134',l2m,L2-leps+134*lG)
    le_('CC (m+1)^2 <= Gamma',lC+2*lm,lG)
    le_('Gamma^-101 <= vs kappa',-101*lG,lvs+lk)
    le_('(4.20): CC(m+1) eps^2/vs <= eps^1.5',lC+lm+2*leps-lvs,1.5*leps)
    le_('(5.10): Gamma^98 mu <= (m+1)^-4 mu/vs /CC',98*lG+lmu,-4*lm+lmu-lvs-lC)
    le_('(6.12): CC mu Gamma^3/f_* (m+1) <= mu^.5 Gamma^-36',lC+lmu+3*lG-lf+lm,lmu/2-36*lG)
    le_('L6.2: Gamma^101 mu^.5 CC <= eps^.5',lC+101*lG+lmu/2,0.5*leps)
    le_('L6.2: CC(m+1) eps^.5 mu Gamma^3 <= mu Gamma^-70',lC+lm+0.5*leps+3*lG,-70*lG)
    le_('L6.2: Gamma^41 eps + CC Gamma^102 eps^2 <= eps^(2/3)',max(41*lG+leps,lC+102*lG+2*leps)+L2,2/3*leps)
    le_('L6.2b: 3(m+1) Gamma^3 + Gamma^-70 <= Gamma^5',math.log(3)+lm+3*lG+1e-9,5*lG)
    le_('L6.2b: CC(m+1) eps^4 <= mu Gamma^-70',lC+lm+4*leps,lmu-70*lG)
    le_('L7.1: Gamma^-7 <= Gamma^-6/(2(m+1))',-7*lG,-6*lG-L2-lm)
    le_('L7.1: sqrt10 Gamma^-24 <= Gamma^-7',0.5*math.log(10)-24*lG,-7*lG)
    le_('L7.1: (m+1)^4 <= Gamma^2',4*lm,2*lG)
    le_('L7.2: CC(m+1) Gamma^3 <= Gamma^4',lC+lm+3*lG,4*lG)
    le_('L7.2: e l_i: CC 2^m mu Gamma^-64 <= mu^.5 Gamma^-31',lC+l2m+lmu-64*lG,lmu/2-31*lG)
    le_('L8.1: CC mu Gamma^5 2^m <= mu^.5 Gamma^38',lC+lmu+5*lG+l2m,lmu/2+38*lG)
    le_('L8.1: CC mu^.5 Gamma^5 <= eps^.9',lC+lmu/2+5*lG,0.9*leps)
    le_('P8.2: CC(m+1)2^-m <= mu^.5 Gamma^-31',lC+lm-l2m,lmu/2-31*lG)
    le_('P8.2: CC(m+1)^1.5 eps^2 <= mu^.5 Gamma^-31',lC+1.5*lm+2*leps,lmu/2-31*lG)
    le_('P8.2: CC Gamma^-7 <= Gamma^-3 (barrier i0 against neighbours)',lC-7*lG,-3*lG)
    le_('P8.2: CC Gamma^-30 <= Gamma^-27',lC-30*lG,-27*lG)
    le_('P8.2: CC Gamma^-2 vs Gamma^-3 (constants absorbed)',lC-3*lG,-2*lG)
    le_('S9.1: eps^1/4 <= eps^1/8 Gamma^-101',leps/4,leps/8-101*lG)
    le_('S9.2: CC 4^m eps^-2 <= eps^-4 Gamma^268',lC+2*l2m-2*leps,-4*leps+268*lG)
    le_('S9.2: Gamma^268 <= Omega^804',268*lG,804*lOm)
    bad=[o for o in out if o[1]<-1e-6]
    print(f'{name}: l={ell:.3g} log Omega={lOm:.4g} log Gamma={lG:.4g} m={m}  (m+1)/l={(m+1)/ell:.4f}  violations: {bad}')
    return out
print('--- examples')
# Sobolev s: omega=2^{s/2}<n>^s
def sob(s,ell):
    n=math.ceil(88*ell); return math.log(ell)+s/2*L2+s*0.5*math.log(1+n*n)
def gev(a,b,ell):
    n=math.ceil(88*ell); return math.log(ell)+0.5*L2+0.5*math.log(1+n*n)+a*n**b
r=run('Sobolev s=1',1e6,sob(1,1e6))
for o in r: print('   %-62s margin %.4g'%o)
run('Sobolev s=1, larger l',1e9,sob(1,1e9))
run('Sobolev s=20',1e8,sob(20,1e8))
run('Gevrey a=1 beta=1/2',1e12,gev(1,.5,1e12))
run('strip a=1e-6',1e8,gev(1e-6,1.0,1e8))
r=run('threshold Omega=eps^{-1e-4}',1e7,1e3)
for o in r: print('   %-62s margin %.4g'%o)
