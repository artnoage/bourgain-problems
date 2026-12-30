import mpmath as mp, random
gold=(mp.sqrt(5)-1)/2
def PP(vals,e):
    pm,p=mp.mpf(0),mp.mpf(1)
    for v in vals: pm,p=p,(e-v)*p-pm
    return p
def wind_from(vals):
    tot=mp.mpf(0)
    for a,b in zip(vals,vals[1:]+vals[:1]): tot+=mp.arg(b/a)
    return int(mp.nint(tot/(2*mp.pi)))
def neg(vals,e):
    c=0; d=None
    for v in vals:
        d=(v-e)-(1/d if d is not None else 0)
        if d==0: d=mp.mpf(10)**(-50)
        if d<0: c+=1
    return c
