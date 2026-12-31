src = open('c14_critical_count.py').read().split("res = defaultdict(Counter)")[0]
exec(src)
cnt = Counter(); target = 60; rows = []
types = ('I','A','B','C-','C+','D','E')
while any(cnt[k] < target for k in types):
    r = sorted(rng.uniform(0,1,3))
    if r[1]+r[2] >= 1+r[0]: continue
    rm = [mpf(float(x)) for x in r]
    e1, e2, g = e1e2g(rm); vM = e2/(2*g); m = vM-(1-e1)**2/(8*g); bmax = acos(max(m, mpf(-1)))
    b = bmax*mpf(rng.uniform()); t = typ(rm, b)
    if cnt[t] >= target: continue
    cnt[t] += 1
    if t == 'I': continue
    c = crit(rm, b, 3001); th = sorted((x[0], x[3], x[1]) for x in c)
    d = min((b2[0]-a[0], a, b2) for a, b2 in zip(th, th[1:]))
    l, t1, t2, V, q, gam = regionII_data(rm)
    b1 = gam-asin(V) if V <= 1 else None; b3 = pi-gam-asin(V) if V <= 1 else None
    rows.append((d[0], t, [round(float(x),5) for x in r], float(b), float(cos(b)-vM), float(b-b1) if b1 is not None else None, float(b-b3) if b3 is not None else None, d[1][1:], d[2][1:]))
rows.sort(key=lambda z: z[0])
print("smallest distances of two critical Theta: dTheta | type | r | beta | cos beta - v_M | beta-beta_1 | beta-beta_3 | (eps2,lam) of both")
for x in rows[:14]: print("%.2e %s r=%s beta=%.5f  N4: %.2e  N5: %s %s   %s %s" % (x[0], x[1], x[2], x[3], x[4], x[5] and "%.2e"%x[5], x[6] and "%.2e"%x[6], np.round(x[7],4), np.round(x[8],4)))
