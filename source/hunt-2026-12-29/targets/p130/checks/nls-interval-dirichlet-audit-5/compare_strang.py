"""Comparison of strang_quad.out (full equation, 24 modes, symplectic scheme) with the resonant normal form of the quadruple (3,11;7,9)."""
import re, subprocess, collections
from reduced_quadruple import reduced, coef
from quadruple_divisor import spectrum
b, f2 = 1.0, 2.0
T = float(sum(coef(1, 2)))
def init(seed):
    d = {}
    for l in subprocess.run(['./initdata', '12', str(seed)], capture_output=True, text=True).stdout.split('\n'):
        if l:
            j, z, th = l.split(); d[int(j)] = (float(z), float(th))
    return d
D0 = {}
summ = collections.defaultdict(list)
for l in open('strang_quad.out'):
    m = re.match(r'n=24 A=(\S+) b=1 f2=2 r=(\S+) T=\S+ dt=\S+ seed=(\d+) low=1: max rel dev \(1; 3,11,7,9\) = (\S+); (\S+) (\S+) (\S+) (\S+) \| mean velocity of the angle / A\^2 = (\S+) \|', l)
    if not m:
        continue
    A, r, seed = float(m[1]), float(m[2]), int(m[3])
    if A not in D0:
        om = spectrum(A, b, f2, 24); D0[A] = om[2] + om[10] - om[6] - om[8]
    d = init(seed)
    I0 = [r * A * A * d[j][0] for j in (3, 11, 7, 9)]
    ph = d[3][1] + d[11][1] - d[7][1] - d[9][1]
    mx = reduced(A, r, I0, ph, b, T, D0[A], 920 / A ** 2, 60000)
    lin = (D0[A] - b / 2 * (I0[0] + I0[1] - I0[2] - I0[3])) / A ** 2
    print("A=%.3f r=%-5g seed=%d: relative change of |q_1|^2 %s; of modes 11,7,9: simulation %s %s %s, normal form %.4f %.4f %.4f; velocity of the angle/A^2: simulation %s, linear theory %.5f"
          % (A, r, seed, m[4], m[6], m[7], m[8], mx[1], mx[2], mx[3], m[9], lin))
    summ[(A, r)].append((max(float(m[6]), float(m[7]), float(m[8])), max(mx[1:])))
for k in sorted(summ, key=lambda k: (-k[0], -k[1])):
    print("A=%.3f r=%-5g  max over modes 11,7,9 and 4 seeds: simulation %.3f, normal form %.3f ; divided by r: %.1f, %.1f" % (*k, max(t[0] for t in summ[k]), max(t[1] for t in summ[k]), max(t[0] for t in summ[k]) / k[1], max(t[1] for t in summ[k]) / k[1]))
print("divisor of the linearization / A^2:", {A: round(D0[A] / A ** 2, 5) for A in D0})
