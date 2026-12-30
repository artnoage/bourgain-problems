"""Control for test_B4: potentials for which (N2) fails must give sigma_d * rho0^{-d/m} -> 0 as lambda -> infinity."""
from test_B4 import *

if __name__ == '__main__':
    # (1) g constant on l={x=0}: v = sin 2 pi x (1 + sin 2 pi x cos 2 pi y), nu large compared with lambda^-2
    v = lambda x, y: sin(2*pi*x)*(1 + sin(2*pi*x)*cos(2*pi*y))
    run('g constant (first condition of (N2) fails), rot', v, lambda Y: 2*pi, 1, 0, mpf(0), 1, mpf(0), 0, gold, sqrt(2)-1, 0, 4, 2, mpf('0.2'), mpf('0.05'), 1)
    # (2) only the last condition fails (S.4): nu = 0, chi=(1,1)
    w1, w2 = gold, sqrt(2)-1
    s1, s2, k1, k2 = sin(2*pi*w1), sin(2*pi*w2), cos(2*pi*w1), cos(2*pi*w2)
    v2 = lambda x, y: s1*s2*(1-cos(2*pi*x))*cos(2*pi*y) - (1-k1)*k2*sin(2*pi*x)*sin(2*pi*y)
    run('S.4 example (last condition of (N2) fails), rot, k=2 inside', v2, lambda Y: -(1-k1)*k2*2*pi*sin(2*pi*Y), 1, 0, mpf(0), 1, mpf(0), 0, w1, w2, 0, 4, 2, mpf('0.2'), mpf('0.05'), 1)
