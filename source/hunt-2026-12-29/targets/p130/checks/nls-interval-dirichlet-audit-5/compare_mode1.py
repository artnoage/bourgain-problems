import subprocess, re, sys
from reduced_quadruple import reduced, coef
from quadruple_divisor import spectrum
b, f2 = 1, 2
T = float(sum(coef(b, f2)))
def init(seed):
    d = {}
    for l in subprocess.run(['./initdata', '12', str(seed)], capture_output=True, text=True).stdout.split('\n'):
        if l:
            j, z, th = l.split(); d[int(j)] = (float(z), float(th))
    return d
for fn in sys.argv[1:]:
    print(fn)
    for l in open(fn):
        m = re.match(r'mode 1 N=(\d+) M=(\S+) A=(\S+) b=(\S+) f2=(\S+) T=(\S+) dt=(\S+) seed=(\d+): .*mass err (\S+) \| per j /A: (.*)', l)
        if not m:
            continue
        r, A, dt, seed = float(m[2]), float(m[3]), float(m[7]), int(m[8])
        per = [float(t) * A for t in m[10].split()]
        sim = [per[j - 1] for j in (3, 11, 7, 9)]
        d = init(seed)
        I0 = [r * A * A * d[j][0] for j in (3, 11, 7, 9)]
        ph = d[3][1] + d[11][1] - d[7][1] - d[9][1]
        om = spectrum(A, float(b), float(f2) , 24)
        d0 = om[2] + om[10] - om[6] - om[8]
        mx = reduced(A, r, I0, ph, b, T, d0, 920 / A ** 2, 100000)
        print("A=%.3f r=%-6g seed=%d dt=%-8g delta0/A^2=%.5f  simulation (3,11,7,9): %s   normal form: %s   mass err %s" % (A, r, seed, dt, d0 / A ** 2, ' '.join('%.4f' % t for t in sim), ' '.join('%.4f' % t for t in mx), m[9]))
