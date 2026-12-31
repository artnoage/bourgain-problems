# Own check of all exponents of Section 5 (independent of check_even.py). Exact rational arithmetic.
# unit: number = rho_*^x ; "A <= B" for numbers  <=>  x_A >= x_B.  'room' = strict inequality needed to absorb constants C(Gamma).
from fractions import Fraction as F
bad=[]
def le(name,xA,xB,strict=True):
    ok = (xA> xB) if strict else (xA>=xB)
    if not ok: bad.append((name,p,be,float(xA),float(xB)))
for p in list(range(1,40))+[100,1000,10**5]:
  for be in (F(1,9),F(1,1000),F(1,10**8)):
    o1=F(1,10**6)*be/p; A=F(5,4)**25; b1=F(1,10**5); b0=b1/A; om=F(1,10**5)*b0*o1/(p+1)
    h1=10*om; h=(p+1)*h1; r=om/200           # r=rho^{1/K_*}, 1/K_* <= om/200 (K>=200/om)
    d=2*p+2
    for w in (b1,b1*F(5,4)):
      hp=lambda k: k*h*p/be                  # exponent of h^{k p/beta}
      hb=lambda k: k*h/be
      # 5.1
      le('i: C h^2<=h1/2',2*h,h1)
      le('ii: h^{-2p/b}<=w^{-1/1000}',-hp(2),-w/1000)
      le('frames orth',F(1,2)-hp(4),F(1,3))
      # 5.1 (a) Cw^{6/5}<=w/2 ; r^{v-u}<=w^2
      le('5.1a',F(6,5)*w,w)
      # 5.1 (b)
      le('5.1b markov',be*w/21-be*w/50,be*w/50)
      le('5.1b existence', be*w/50, 2*h1)
      le('5.1b frame', F(2,5)*w-w/1000, w/4)
      # 5.2
      le('5.2 a',w/4,w/5); le('5.2 meas',be*w/50,be*w/60)
      # 5.3
      le('5.3 exist frame', o1*w, h1)
      le('5.3 VW', F(1,2)-2*(hp(2)+F(6,5)*w), F(1,3)); le('5.3 VW w^-4',-2*(hp(2)+F(6,5)*w),-4*w)
      le('5.3 nbhd',F(1,3),F(1,4))
      le('5.3 dist(a,V)',F(1,2)-hp(2)-F(6,5)*w,F(1,3))
      # 5.4 step 1
      le('S1',F(1,4)-hp(2),F(1,5)); le('S1b',F(1,2)-hp(2),F(1,5))
      # long frames b vs b^R: 2h^{2/b}-C rho^{1/4}h^{-2p/b} >= h^{2/b}
      le('S0',F(1,4)-hp(2),hb(2))
      # step 2
      le('S2 number*w^{2o1/5}',F(2,5)*o1*w-40*h,o1*w/7); le('S2 exc',be*w/60,o1*w/7)
      le('S2 w^6',F(1,4),6*w)
      # step 3
      le('S3 bonf', 0, -h); le('S3 pairs', 40*h-32*h, 0); le('S3 common',F(60,3)*w,6*w)
      # step 4
      le('S4 M',3*h,(2*p+3)*h1,strict=False); 
      if p>0: pass
      le('S4 eps', F(1,5)-hp(2)-F(5,4)*w, F(1,6))
      le('S4 dep w',o1*w-h,h)     # w^{o1} h^{-1} <= h
      le('S4 bad', 2*h-h1, h/2)
      le('S4 fubini',15*h-3*h,8*h); le('S4 S2part',o1*w/7,15*h)
      le('S4 F1', 8*h, h1); 
      le('S4 D1', 18*h, h1+16*h)
      le('S4 w54',F(1,4),F(5,4)*w); le('S4 65',F(5,4)*w,F(6,5)*w)
      # step 5
      le('S5a',F(1,9),F(1,10)); le('S5b frame',19*h,18*h); le('S5b w',o1*w,18*h)
      le('S5b V',F(1,9)-hp(19)-F(6,5)*w,F(1,9)-2*w); le('S5b PV',F(1,2)-hp(19)-F(6,5)*w,F(1,9)-4*w)
      le('S5b fin',F(1,9)-4*w-hp(2),F(1,10))
      le('S5c 80',F(1,1000),80*w,strict=False); le('S5c eps',F(1,6),60*w); le('S5c fin',40*w,30*w); le('S5c rho14',F(1,4),30*w)
      # 5.4 / 5.5
      le('ref meas',21*h,h+18*h+h1)
      le('5.5b',w/4,w/5); le('5.5c',F(1,10),60*w); le('5.5c 1.10',100*h,18*h); le('5.5c n',30*w,25*w); le('5.5c rK8',F(1,1000),25*w)
      le('5.5c card',-100*h,-150*h)
      # 5.6
      le('5.6 hoelder',481*h,180*h+300*h); le('5.6 close',be*w-600*h,482*h); le('5.6 circ',o1*w-600*h,482*h)
      le('5.6 eps1',F(25,2)*w-w,11*w); le('5.6 783',783*h,482*h+300*h); le('5.6 2000',2000*h,(783+300)*h)
      le('5.6 w9 vs w5 vs w4',5*w,4*w)
      # 5.7
      le('5.7a',F(7,2)*w-2*r,F(10,3)*w); le('5.7a meas',3*be*w-4000*h,be*w)
      le('5.7b eps', F(7,2)*w-3*r, w); le('5.7b meas',be*w/5,be*w/6)
      # 5.8
      le('5.8',50*h,45*h); le('5.8b',be*w/6,45*h); le('5.8c',o1*w,45*h)
      # 5.9
      le('5.9 exc',o1*w-2500*h,o1*w/2); le('5.9 long',be*w/(100*p),o1*w)
      le('5.9 fin',3*w-F(6,5)*w-w/100,F(3,2)*w); le('5.9 fin2',F(1,10)-F(6,5)*w-w/100,F(3,2)*w)
      # 5.10
      le('5.10 exc',o1*w-2000*h,o1*w/2); le('5.10 orth',F(1,2)-hp(2),F(7,2)*w); le('5.10 line',F(7,2)*w,F(6,5)*w)
      # 5.11
      le('5.11 eps<=w^8',F(1,11),8*w); le('5.11 B',F(1,22),F(1,23)); le('5.11 nb',F(1,10),F(1,11)); le('5.11 4.3',F(1,23)-F(12,1000),w)
      # Lemma 4.2, 4.3 as used
      le('4.2 iii',F(7,10)*be*w-o1*w-d*r,o1*w); le('4.2 fin',o1*w,F(4,5)*o1*w); le('4.2 idx',F(2,5)*o1*w-2500*h,o1*w/7)
      le('4.3',be*w/2-o1*w-2500*h,be*w/5)
print('violations:',len(bad)); print(sorted(set(b[0] for b in bad))); print(bad[:6])
