# (w1): |P(omega)| >= c H^-8 for integer polynomials of degree <= 2 and height <= H: smallest values for three frequencies (exact integers + 60 digits)
import mpmath as mp
mp.mp.dps=60
oms={'golden':(mp.sqrt(5)-1)/2,'2^(1/3)-1':mp.cbrt(2)-1,'pi-3':mp.pi-3,'e-2':mp.e-2}
for nm,w in oms.items():
    row=[]
    for H in (5,10,20,40,80,160):
        best=None
        for a in range(0,H+1):
            for b in range(-H,H+1):
                if a==0 and b<0: continue
                val=a*w*w+b*w; c=-int(mp.nint(val))
                if abs(c)>H: continue
                if a==0 and b==0: continue
                x=abs(val+c)
                if best is None or x<best[0]: best=(x,(a,b,c))
        row.append('%d: %s %s'%(H,mp.nstr(best[0],4),best[1]))
    print(nm,' | '.join(row))
