# exponents of the two second derivations in AUDIT.md (exact rational arithmetic); convention as in exps.py: le(A,B) means rho^A <= rho^B with room for constants
from fractions import Fraction as F
bad=[]; cnt=0
def le(n,a,b):
    global cnt; cnt+=1
    if not a>b: bad.append((n,p,be,float(a),float(b)))
for p in list(range(1,61))+[1000]:
  for be in (F(1,9),F(1,1000),F(1,10**8)):
    o1=F(1,10**6)*be/p; A=F(5,4)**25; b1=F(1,10**5); b0=b1/A; om=F(1,10**5)*b0*o1/(p+1); h1=10*om; h=(p+1)*h1
    for w in (b1,b1*F(5,4)):
      hp=lambda k: k*h*p/be
      # 5.4 second derivation
      le('n close',F(1,5)-F(1,6)-hp(2)-F(5,4)*w,F(1,40)); le('n close w7',F(1,40),7*w); le('4.5',F(1,4),7*w); 
      le('M prime',3*h+F(1,10**30),(2*p+4)*h1)
      le('fubini',F(2,5)*o1*w-o1*w/8-3*h,o1*w/4)
      le('b',F(1,4)-hp(2)-F(5,4)*w,F(1,5)); le('b long frames',F(1,4)-hp(4)-F(5,4)*w,F(1,5)); le('a',F(1,6),F(1,7))
      # (c) by pairs: error/spread
      le('pairs eps/w^6',F(1,6)-6*w,F(1,7)); le('pairs y*',80*w-6*w,70*w); le('pairs number',-31*h,-32*h)
      # 5.6 second derivation
      le('pairs CS',271*h,120*h+150*h); le('removed',o1*w-450*h,272*h); le('removed2',be*w-450*h,272*h)
      le('fibre',422*h,271*h+150*h); le('good lam', 573*h, 422*h+150*h); le('mu mass',724*h,573*h+150*h)
      s=F(41,4)*w; e1=F(23,2)*w
      le('sep: 6 eps1/s <= w/2',e1-s,w); le('bonf',o1*w,2*724*h)
      le('pigeon',1147*h,422*h+724*h); le('final',2000*h,1147*h+300*h); le('in w10',s,10*w); le('w9',s,9*w)
print('checks',cnt,'violations',len(bad),bad[:5])
