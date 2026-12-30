"""Maxima over all lines of the t02 batches."""
import re, glob, collections
fl = r'[-+0-9.e]+'
rows = []; other = 0
for f in sorted(glob.glob('out_t02_*.txt')):
    for L in open(f):
        m = re.match(r'r\s+(\d+)\s+(\S+)\s+empty (\d+) V- (%s) relerr\(V-,V\+\) (%s) \(3\.7\) (%s) (%s) \(3\.3\) (%s) (%s) \| delta- (\[.*?\]) res\s+(%s) norm\(3\.9\) (\w+) \| delta\+ (\[.*?\]) res\s+(%s) norm\(3\.9\) (\w+)' % ((fl,)*8), L)
        if not m:
            if L.strip(): other += 1; print('UNPARSED', f, L[:160])
            continue
        g = m.groups()
        rows.append((f, int(g[0]), g[1], int(g[2]), float(g[3]), float(g[4]), float(g[5]), float(g[6]), float(g[7]), float(g[8]), g[9], float(g[10]), g[11], g[12], float(g[13]), g[14]))
print('coins', len(rows), 'unparsed', other, 'by r', dict(sorted(collections.Counter(x[1] for x in rows).items())))
print('max relerr V', max(abs(x[5]) for x in rows))
print('max |(3.7)|  ', max(max(abs(x[6]), abs(x[7])) for x in rows))
print('max |(3.3)|  ', max(max(abs(x[8]), abs(x[9])) for x in rows))
print('max residual of the integer relation', max(max(abs(x[11]), abs(x[14])) for x in rows))
print('norm (3.9) false:', sum((x[12] != 'True')+(x[15] != 'True') for x in rows))
v = sorted(max(abs(x[6]), abs(x[7])) for x in rows)
print('(3.7) sorted tail', ['%.1e' % a for a in v[-8:]], 'median %.1e' % v[len(v)//2])
c = collections.Counter()
for x in rows:
    for s in (x[10], x[13]):
        k = eval(s); c[(k[0], k[1], k[2], tuple(sorted(abs(a) for a in k[3:])))] += 1
print('integer vectors (M,m_b,mu_1,sorted |m_i|):'); [print('  ', k, n) for k, n in c.most_common()]
